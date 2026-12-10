// The only door into the catalog context (ADR-001). Plain data, no classes.
import { addProduct, changePrice, clearCatalog, findProduct } from "./catalog.ts";

export type ProductView = { sku: string; name: string; priceRappen: number; weightGrams: number };

export const catalog = {
  add: (p: ProductView) => addProduct(p),
  changePrice,
  lookup: (sku: string): ProductView | undefined => findProduct(sku),
  clear: clearCatalog,
};
