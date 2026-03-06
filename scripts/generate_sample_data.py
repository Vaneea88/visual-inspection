#!/usr/bin/env python3
"""
Sample Data Generator for Visual Inspection System
Generates synthetic images of "products" with and without defects
"""

import os
import numpy as np
from PIL import Image, ImageDraw
import random

def create_good_product(size=(224, 224)):
    """Create a good quality product image"""
    # Create a clean white background
    img = Image.new('RGB', size, (255, 255, 255))
    draw = ImageDraw.Draw(img)

    # Draw a simple product shape (like a circular component)
    center = (size[0] // 2, size[1] // 2)
    radius = min(size) // 3

    # Draw main product circle
    draw.ellipse(
        [(center[0] - radius, center[1] - radius),
         (center[0] + radius, center[1] + radius)],
        fill=(200, 200, 200),
        outline=(100, 100, 100),
        width=2
    )

    # Add some subtle texture/details
    for _ in range(20):
        x = random.randint(0, size[0])
        y = random.randint(0, size[1])
        draw.ellipse([(x-1, y-1), (x+1, y+1)], fill=(180, 180, 180))

    return img

def create_defective_product(size=(224, 224)):
    """Create a defective product image"""
    # Start with a good product
    img = create_good_product(size)
    draw = ImageDraw.Draw(img)

    # Randomly add defects
    defect_type = random.choice(['scratch', 'stain', 'dent', 'crack'])

    if defect_type == 'scratch':
        # Add a scratch line
        start_x = random.randint(50, size[0]-50)
        start_y = random.randint(50, size[1]-50)
        end_x = start_x + random.randint(-30, 30)
        end_y = start_y + random.randint(-30, 30)
        draw.line([(start_x, start_y), (end_x, end_y)],
                 fill=(50, 50, 50), width=2)

    elif defect_type == 'stain':
        # Add a stain
        stain_x = random.randint(30, size[0]-30)
        stain_y = random.randint(30, size[1]-30)
        stain_radius = random.randint(5, 15)
        draw.ellipse(
            [(stain_x - stain_radius, stain_y - stain_radius),
             (stain_x + stain_radius, stain_y + stain_radius)],
            fill=(150, 100, 50)
        )

    elif defect_type == 'dent':
        # Add a dent (dark circle)
        dent_x = random.randint(40, size[0]-40)
        dent_y = random.randint(40, size[1]-40)
        dent_radius = random.randint(8, 20)
        draw.ellipse(
            [(dent_x - dent_radius, dent_y - dent_radius),
             (dent_x + dent_radius, dent_y + dent_radius)],
            fill=(80, 80, 80)
        )

    elif defect_type == 'crack':
        # Add a crack (jagged line)
        points = []
        start_x = random.randint(30, size[0]-30)
        start_y = random.randint(30, size[1]-30)
        for i in range(5):
            points.append((
                start_x + i * 10 + random.randint(-5, 5),
                start_y + random.randint(-10, 10)
            ))
        draw.line(points, fill=(30, 30, 30), width=3)

    return img

def generate_sample_data(num_good=50, num_defective=50):
    """Generate sample training data"""

    # Create directories if they don't exist
    os.makedirs('data/train/good', exist_ok=True)
    os.makedirs('data/train/defective', exist_ok=True)

    print(f"Generating {num_good} good product images...")

    # Generate good products
    for i in range(num_good):
        img = create_good_product()
        filename = f"data/train/good/good_product_{i+1:03d}.jpg"
        img.save(filename, 'JPEG', quality=95)

    print(f"Generating {num_defective} defective product images...")

    # Generate defective products
    for i in range(num_defective):
        img = create_defective_product()
        filename = f"data/train/defective/defective_product_{i+1:03d}.jpg"
        img.save(filename, 'JPEG', quality=95)

    print("Sample data generation complete!")
    print(f"Created {num_good} good images in data/train/good/")
    print(f"Created {num_defective} defective images in data/train/defective/")

if __name__ == "__main__":
    # Set random seed for reproducible results
    random.seed(42)
    np.random.seed(42)

    generate_sample_data()