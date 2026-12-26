"""One-Line Recipe for the Perfect Bowl of Ramen (<=200 characters)."""

RECIPE = (
    "Simmer pork bones, ginger, garlic & scallion 6h, strain, season with soy, "
    "mirin, sesame oil & white pepper, pour over springy noodles with chashu, "
    "ajitama egg, nori, corn & scallions, slurp hot."
)

if __name__ == "__main__":
    assert len(RECIPE) <= 200, len(RECIPE)
    print(RECIPE)
