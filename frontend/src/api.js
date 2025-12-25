import axios from 'axios';

const AjeebUrl = 'http://localhost:8000/api/';

const api = axios.create({
    baseURL: AjeebUrl,
    headers: {
        'Content-Type': 'application/json',
    },
});

export const setMantra = (mantra) => {
    if (mantra) {
        api.defaults.headers.common['Authorization'] = `Bearer ${mantra}`;
    } else {
        delete api.defaults.headers.common['Authorization'];
    }
};

export const loginKaro = async (naam, paswad) => {
    const jawab = await api.post('token/', { username: naam, password: paswad });
    return jawab.data;
};

export const getSabMakans = async () => {
    const jawab = await api.get('makans/');
    return jawab.data;
};

export const createMakan = async (data) => {
    const jawab = await api.post('makans/', data);
    return jawab.data;
};

export const getProjektoKhulasa = async (id) => {
    const jawab = await api.get(`projektos/${id}/ai_khulasa/`);
    return jawab.data;
};

export default api;
