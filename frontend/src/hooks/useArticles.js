import { useQuery, useMutation, useQueryClient } from 'react-query';
import { articlesApi } from '../utils/api';

export const useArticles = (params = {}) => {
  return useQuery(
    ['articles', params],
    () => articlesApi.getAll(params),
    {
      select: (response) => response.data, // Extract data from axios response
      staleTime: 5 * 60 * 1000, // 5 minutes
    }
  );
};

export const useArticle = (id) => {
  return useQuery(
    ['article', id],
    () => articlesApi.getById(id),
    {
      select: (response) => response.data, // Extract article data from axios response
      enabled: !!id,
    }
  );
};

export const useFeaturedArticles = () => {
  return useQuery(
    ['articles', 'featured'],
    () => articlesApi.getFeatured(),
    {
      select: (response) => response.data, // Extract data from axios response
      staleTime: 10 * 60 * 1000, // 10 minutes
    }
  );
};

export const useTrendingArticles = () => {
  return useQuery(
    ['articles', 'trending'],
    () => articlesApi.getTrending(),
    {
      select: (response) => response.data, // Extract data from axios response
      staleTime: 10 * 60 * 1000, // 10 minutes
    }
  );
};

export const useCategoryArticles = (category, params = {}) => {
  return useQuery(
    ['articles', 'category', category, params],
    () => articlesApi.getByCategory(category, params),
    {
      select: (response) => response.data, // Extract data from axios response
      enabled: !!category,
    }
  );
};

export const useSubcategoryArticles = (category, subcategory, params = {}) => {
  return useQuery(
    ['articles', 'subcategory', category, subcategory, params],
    async () => {
      const response = await articlesApi.getBySubcategory(category, subcategory, params);
      return response.data; // Extract data from axios response
    },
    {
      enabled: !!(category && subcategory),
      staleTime: 5 * 60 * 1000, // 5 minutes
    }
  );
};

export const useFreeArticles = (params = {}) => {
  return useQuery(
    ['articles', 'free', params],
    () => articlesApi.getFree(params),
    {
      select: (response) => response.data, // Extract data from axios response
      staleTime: 5 * 60 * 1000, // 5 minutes
    }
  );
};

export const usePremiumArticles = (params = {}) => {
  return useQuery(
    ['articles', 'premium', params],
    () => articlesApi.getPremium(params),
    {
      select: (response) => response.data, // Extract data from axios response
      staleTime: 5 * 60 * 1000, // 5 minutes
    }
  );
};

export const useCreateArticle = () => {
  const queryClient = useQueryClient();

  return useMutation(
    (articleData) => articlesApi.create(articleData),
    {
      onSuccess: () => {
        // Invalidate and refetch articles
        queryClient.invalidateQueries(['articles']);
      },
    }
  );
};