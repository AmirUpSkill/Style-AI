import type { SearchResponse, SearchResquest } from "@/types";
import axios from "axios";


const API_BASE_URL = 'http://localhost:8000/api/v1';

export const searchProducts = async (query: string): Promise<SearchResponse> => {
    try {
        const requestBody : SearchResquest = { query } ; 
        const response = await axios.post<SearchResponse>(
            `${API_BASE_URL}/search`,
            requestBody
        );
        return response.data;
    }catch(error){
        console.error("Error fetching search results :" , error);
        throw new Error("Failed to fetch search results from the API.");
    }
}