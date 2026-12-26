import React from 'react';
import { useDispatch, useSelector } from 'react-redux';
import { addFavorite, removeFavorite } from '../features/favorites/favoritesSlice.js';
export default function FavoriteButton({ id, title }) {
  const dispatch = useDispatch();
  const favorite = useSelector((state) => state.favorites.ids.includes(id));
  return <button type="button" className="button secondary" aria-pressed={favorite} aria-label={`${favorite ? 'Remove Favorite' : 'Add Favorite'}: ${title}`} onClick={() => dispatch(favorite ? removeFavorite(id) : addFavorite(id))}>{favorite ? 'Remove Favorite' : 'Add Favorite'}</button>;
}
