// Apple encrypted DMG v2 with a published 16-byte AES key and 20-byte IV seed.
// Format reference: vfdecrypt.c in dmg2img. Operates on local files only.
import { createDecipheriv, createHmac } from 'node:crypto';
import { openSync, closeSync, fstatSync, readSync, writeSync, renameSync, existsSync } from 'node:fs';

const [inputPath, outputPath, publishedKey] = process.argv.slice(2);
if (!inputPath || !outputPath || !/^[0-9a-f]{72}$/i.test(publishedKey ?? '')) {
  throw new Error('Usage: node decrypt-rootfs.mjs INPUT.dmg OUTPUT.dmg PUBLISHED_HEX_KEY');
}
if (existsSync(outputPath)) throw new Error('Output already exists');

const input = openSync(inputPath, 'r');
const temporary = outputPath + '.part';
try {
  const header = Buffer.alloc(72);
  if (readSync(input, header) !== header.length ||
      header.toString('ascii', 0, 8) !== 'encrcdsa' || header.readUInt32BE(8) !== 2) {
    throw new Error('Expected an encrcdsa v2 header');
  }
  const blockSize = header.readUInt32BE(52);
  const dataSize = Number(header.readBigUInt64BE(56));
  const dataOffset = Number(header.readBigUInt64BE(64));
  const blocks = Math.ceil(dataSize / blockSize);
  if (blockSize < 16 || blockSize > 65536 || blockSize % 16 ||
      dataSize < 512 || !Number.isSafeInteger(dataSize) ||
      !Number.isSafeInteger(dataOffset) || dataOffset < header.length ||
      blocks > 2 ** 32 || dataOffset + blocks * blockSize > fstatSync(input).size) {
    throw new Error('Invalid encrypted image bounds');
  }

  const secret = Buffer.from(publishedKey, 'hex');
  const aesKey = secret.subarray(0, 16);
  const ivSeed = secret.subarray(16);
  const blockNumber = Buffer.alloc(4);
  function decrypt(block, index) {
    blockNumber.writeUInt32BE(index);
    const iv = createHmac('sha1', ivSeed).update(blockNumber).digest().subarray(0, 16);
    const cipher = createDecipheriv('aes-128-cbc', aesKey, iv).setAutoPadding(false);
    const decoded = cipher.update(block);
    cipher.final();
    return decoded;
  }

  const trailerIndex = Math.floor((dataSize - 512) / blockSize);
  const trailerOffset = (dataSize - 512) % blockSize;
  const trailerHeadBlocks = Math.ceil((trailerOffset + 4) / blockSize);
  const trailerHead = Buffer.alloc(trailerHeadBlocks * blockSize);
  if (readSync(input, trailerHead, 0, trailerHead.length, dataOffset + trailerIndex * blockSize)
      !== trailerHead.length) {
    throw new Error('Could not read UDIF trailer');
  }
  const decodedTrailer = Buffer.concat(Array.from({ length: trailerHeadBlocks }, (_, index) =>
    decrypt(trailerHead.subarray(index * blockSize, (index + 1) * blockSize), trailerIndex + index)));
  if (decodedTrailer.toString('ascii', trailerOffset, trailerOffset + 4) !== 'koly') {
    throw new Error('Decrypted UDIF trailer lacks the koly signature');
  }

  const output = openSync(temporary, 'wx');
  try {
    const batchBlocks = Math.floor(1024 * 1024 / blockSize);
    const encoded = Buffer.alloc(batchBlocks * blockSize);
    const decoded = Buffer.alloc(encoded.length);
    for (let first = 0; first < blocks; first += batchBlocks) {
      const count = Math.min(batchBlocks, blocks - first);
      const length = count * blockSize;
      if (readSync(input, encoded, 0, length, dataOffset + first * blockSize) !== length) {
        throw new Error(`Truncated ciphertext at block ${first}`);
      }
      for (let index = 0; index < count; index++) {
        const start = index * blockSize;
        decrypt(encoded.subarray(start, start + blockSize), first + index).copy(decoded, start);
      }
      const outputLength = Math.min(length, dataSize - first * blockSize);
      if (writeSync(output, decoded, 0, outputLength) !== outputLength) {
        throw new Error(`Short write at block ${first}`);
      }
    }
  } finally {
    closeSync(output);
  }
  renameSync(temporary, outputPath);
  console.log(`UDIF verified (koly); ${dataSize} bytes, blocks of ${blockSize} bytes`);
} finally {
  closeSync(input);
}
