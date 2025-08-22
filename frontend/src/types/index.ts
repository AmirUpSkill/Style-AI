export interface ProductItem {
    title: string;
    url: string;
    description: string;
    imageUrl: string;
    source: string;
}

export interface SearchResponse {
    success: boolean;
    items: ProductItem[];
}

export interface SearchResquest {
    query: string;
}