// Catalog context: products, prices, weights.

export type Product = {
  sku: string;
  name: string;
  priceRappen: number;
  weightGrams: number;
};

const products = new Map<string, Product>();

export function addProduct(product: Product): void {
  products.set(product.sku, { ...product });
}

export function changePrice(sku: string, priceRappen: number): void {
  const product = products.get(sku);
  if (!product) throw new Error(`unknown product ${sku}`);
  product.priceRappen = priceRappen;
}

export function findProduct(sku: string): Product | undefined {
  const product = products.get(sku);
  return product && { ...product };
}

export function clearCatalog(): void {
  products.clear();
}
