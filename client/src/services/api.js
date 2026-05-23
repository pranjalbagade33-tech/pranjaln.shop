import axios from 'axios';

const API_BASE = import.meta.env.VITE_API_BASE_URL || 'http://127.0.0.1:8000/api';

const client = axios.create({
  baseURL: API_BASE,
  headers: {
    'Content-Type': 'application/json',
  },
});

export const fetchProjects = () => client.get('/projects/').then((res) => res.data);
export const fetchProjectDetail = (slug) => client.get(`/projects/${slug}/`).then((res) => res.data);
export const fetchSkills = () => client.get('/skills/').then((res) => res.data);
export const fetchCertifications = () => client.get('/certifications/').then((res) => res.data);
export const submitContactForm = (payload) => client.post('/contact/', payload).then((res) => res.data);

export default client;
