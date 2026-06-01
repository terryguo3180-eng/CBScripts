from PIL import Image

textures = {}

for filename in [
    'sandstone',
    'sandstone_top',
    'sandstone_bottom',

    'oak_log',
    'oak_log_top',

    'bricks',

    'dirt',

    'sand',

    'oak_planks',

    'crafting_table_front',
    'crafting_table_side',
    'crafting_table_top',

    'stone',

    'cobblestone',

    'grass_block_side',
    'grass_block_top'
]:
    image = Image.open(f'{filename}.png').convert('RGB')

    for i in range(16):
        for j in range(16):
            r, g, b = image.getpixel((i, j)) # type: ignore
            color = r*65536 + g*256 + b - 16777216
            textures[f'{filename}_{i}_{j}'] = color