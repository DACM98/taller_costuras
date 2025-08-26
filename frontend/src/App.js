import React, { useState, useEffect } from 'react';
import './App.css';
import axios from 'axios';
import { Button } from './components/ui/button';
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from './components/ui/card';
import { Badge } from './components/ui/badge';
import { Tabs, TabsContent, TabsList, TabsTrigger } from './components/ui/tabs';
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger } from './components/ui/dialog';
import { Input } from './components/ui/input';
import { Label } from './components/ui/label';
import { Textarea } from './components/ui/textarea';
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from './components/ui/select';
import { Separator } from './components/ui/separator';
import { Scissors, Palette, Crown, Shirt, ShoppingBag, User, BarChart3, Package, Calendar, Star, Phone, Mail, Clock, CheckCircle, AlertCircle, Settings } from 'lucide-react';
import { useToast } from './hooks/use-toast';
import { Toaster } from './components/ui/sonner';
import { toast } from 'sonner';

const BACKEND_URL = process.env.REACT_APP_BACKEND_URL;
const API = `${BACKEND_URL}/api`;

function App() {
  const [services, setServices] = useState([]);
  const [orders, setOrders] = useState([]);
  const [gallery, setGallery] = useState([]);
  const [materials, setMaterials] = useState([]);
  const [stats, setStats] = useState({});
  const [activeView, setActiveView] = useState('client');
  const [selectedService, setSelectedService] = useState(null);
  const [isOrderDialogOpen, setIsOrderDialogOpen] = useState(false);

  // Order form state
  const [orderForm, setOrderForm] = useState({
    client_name: '',
    client_phone: '',
    services: [],
    notes: '',
    delivery_date: ''
  });

  useEffect(() => {
    loadInitialData();
  }, []);

  const loadInitialData = async () => {
    try {
      await Promise.all([
        loadServices(),
        loadOrders(),
        loadGallery(),
        loadMaterials(),
        loadStats()
      ]);
    } catch (error) {
      toast.error('Error loading data');
    }
  };

  const loadServices = async () => {
    try {
      const response = await axios.get(`${API}/services`);
      setServices(response.data);
    } catch (error) {
      console.error('Error loading services:', error);
    }
  };

  const loadOrders = async () => {
    try {
      const response = await axios.get(`${API}/orders`);
      setOrders(response.data);
    } catch (error) {
      console.error('Error loading orders:', error);
    }
  };

  const loadGallery = async () => {
    try {
      const response = await axios.get(`${API}/gallery`);
      setGallery(response.data);
    } catch (error) {
      console.error('Error loading gallery:', error);
    }
  };

  const loadMaterials = async () => {
    try {
      const response = await axios.get(`${API}/materials`);
      setMaterials(response.data);
    } catch (error) {
      console.error('Error loading materials:', error);
    }
  };

  const loadStats = async () => {
    try {
      const response = await axios.get(`${API}/dashboard/stats`);
      setStats(response.data);
    } catch (error) {
      console.error('Error loading stats:', error);
    }
  };

  const handleCreateOrder = async () => {
    try {
      if (!orderForm.client_name || !orderForm.client_phone || orderForm.services.length === 0) {
        toast.error('Por favor completa todos los campos requeridos');
        return;
      }

      await axios.post(`${API}/orders`, orderForm);
      toast.success('Pedido creado exitosamente');
      setIsOrderDialogOpen(false);
      setOrderForm({
        client_name: '',
        client_phone: '',
        services: [],
        notes: '',
        delivery_date: ''
      });
      loadOrders();
      loadStats();
    } catch (error) {
      toast.error('Error al crear el pedido');
    }
  };

  const updateOrderStatus = async (orderId, status) => {
    try {
      await axios.put(`${API}/orders/${orderId}/status`, null, {
        params: { status }
      });
      toast.success('Estado actualizado correctamente');
      loadOrders();
      loadStats();
    } catch (error) {
      toast.error('Error al actualizar el estado');
    }
  };

  const getCategoryIcon = (category) => {
    switch (category) {
      case 'alterations': return <Scissors className="h-5 w-5" />;
      case 'custom_tailoring': return <Shirt className="h-5 w-5" />;
      case 'repairs': return <Settings className="h-5 w-5" />;
      case 'embroidery': return <Palette className="h-5 w-5" />;
      case 'formal_wear': return <Crown className="h-5 w-5" />;
      default: return <Scissors className="h-5 w-5" />;
    }
  };

  const getCategoryName = (category) => {
    const names = {
      'alterations': 'Ajustes',
      'custom_tailoring': 'Sastrería Personalizada',
      'repairs': 'Reparaciones',
      'embroidery': 'Bordados',
      'formal_wear': 'Ropa Formal'
    };
    return names[category] || category;
  };

  const getStatusColor = (status) => {
    switch (status) {
      case 'pending': return 'bg-amber-100 text-amber-800';
      case 'in_progress': return 'bg-blue-100 text-blue-800';
      case 'completed': return 'bg-green-100 text-green-800';
      case 'cancelled': return 'bg-red-100 text-red-800';
      default: return 'bg-gray-100 text-gray-800';
    }
  };

  const getStatusIcon = (status) => {
    switch (status) {
      case 'pending': return <Clock className="h-4 w-4" />;
      case 'in_progress': return <AlertCircle className="h-4 w-4" />;
      case 'completed': return <CheckCircle className="h-4 w-4" />;
      case 'cancelled': return <AlertCircle className="h-4 w-4" />;
      default: return <Clock className="h-4 w-4" />;
    }
  };

  // Client View Component
  const ClientView = () => (
    <div className="min-h-screen">
      {/* Hero Section */}
      <section className="relative bg-gradient-to-br from-amber-50 to-orange-100 py-20 px-6">
        <div className="max-w-6xl mx-auto text-center">
          <div className="flex justify-center mb-8">
            <div className="p-4 bg-white rounded-full shadow-lg">
              <Scissors className="h-12 w-12 text-amber-600" />
            </div>
          </div>
          <h1 className="text-5xl font-bold text-gray-900 mb-6 font-serif">
            Atelier de Costura Premium
          </h1>
          <p className="text-xl text-gray-600 mb-8 max-w-2xl mx-auto">
            Expertos en confección personalizada, ajustes y reparaciones de alta calidad. 
            Transformamos tus prendas con maestría artesanal.
          </p>
          <Dialog open={isOrderDialogOpen} onOpenChange={setIsOrderDialogOpen}>
            <DialogTrigger asChild>
              <Button size="lg" className="bg-amber-600 hover:bg-amber-700 text-white px-8 py-4 rounded-full">
                <ShoppingBag className="mr-2 h-5 w-5" />
                Solicitar Servicio
              </Button>
            </DialogTrigger>
          </Dialog>
        </div>
      </section>

      {/* Services Section */}
      <section className="py-16 px-6 bg-white">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-12">
            <h2 className="text-4xl font-bold text-gray-900 mb-4 font-serif">Nuestros Servicios</h2>
            <p className="text-lg text-gray-600 max-w-2xl mx-auto">
              Ofrecemos una amplia gama de servicios de costura profesional para satisfacer todas tus necesidades
            </p>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-8">
            {services.map((service) => (
              <Card key={service.id} className="group hover:shadow-lg transition-all duration-300 border-0 shadow-md">
                <div className="aspect-video overflow-hidden rounded-t-lg">
                  <img 
                    src={service.image_url} 
                    alt={service.name}
                    className="w-full h-full object-cover group-hover:scale-105 transition-transform duration-300"
                  />
                </div>
                <CardHeader className="pb-3">
                  <div className="flex items-center justify-between mb-2">
                    <div className="flex items-center space-x-2">
                      {getCategoryIcon(service.category)}
                      <Badge variant="secondary" className="text-xs">
                        {getCategoryName(service.category)}
                      </Badge>
                    </div>
                    <span className="text-lg font-bold text-amber-600">
                      ${service.base_price}
                    </span>
                  </div>
                  <CardTitle className="text-xl">{service.name}</CardTitle>
                </CardHeader>
                <CardContent className="pt-0">
                  <p className="text-gray-600 mb-4">{service.description}</p>
                  <div className="flex items-center justify-between">
                    <span className="text-sm text-gray-500 flex items-center">
                      <Calendar className="h-4 w-4 mr-1" />
                      {service.duration_days} días
                    </span>
                    <Button 
                      variant="outline" 
                      size="sm"
                      onClick={() => {
                        setOrderForm(prev => ({
                          ...prev,
                          services: [...prev.services, service.id]
                        }));
                        setIsOrderDialogOpen(true);
                      }}
                    >
                      Seleccionar
                    </Button>
                  </div>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Gallery Section */}
      <section className="py-16 px-6 bg-gray-50">
        <div className="max-w-6xl mx-auto">
          <div className="text-center mb-12">
            <h2 className="text-4xl font-bold text-gray-900 mb-4 font-serif">Galería de Trabajos</h2>
            <p className="text-lg text-gray-600">Algunos de nuestros trabajos más destacados</p>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {gallery.slice(0, 6).map((item) => (
              <Card key={item.id} className="overflow-hidden border-0 shadow-md">
                <div className="aspect-square overflow-hidden">
                  <img 
                    src={item.image_url} 
                    alt={item.title}
                    className="w-full h-full object-cover hover:scale-105 transition-transform duration-300"
                  />
                </div>
                <CardContent className="p-4">
                  <h3 className="font-semibold text-lg mb-1">{item.title}</h3>
                  <p className="text-gray-600 text-sm">{item.description}</p>
                  <Badge variant="outline" className="mt-2">
                    {getCategoryName(item.category)}
                  </Badge>
                </CardContent>
              </Card>
            ))}
          </div>
        </div>
      </section>

      {/* Contact Section */}
      <section className="py-16 px-6 bg-amber-600">
        <div className="max-w-4xl mx-auto text-center text-white">
          <h2 className="text-4xl font-bold mb-6 font-serif">Contáctanos</h2>
          <p className="text-xl mb-8 opacity-90">
            ¿Tienes alguna consulta o necesitas un presupuesto personalizado?
          </p>
          <div className="flex flex-col md:flex-row justify-center items-center space-y-4 md:space-y-0 md:space-x-8">
            <div className="flex items-center space-x-2">
              <Phone className="h-5 w-5" />
              <span>+1 (555) 123-4567</span>
            </div>
            <div className="flex items-center space-x-2">
              <Mail className="h-5 w-5" />
              <span>info@ateliercostura.com</span>
            </div>
          </div>
        </div>
      </section>

      {/* Order Dialog */}
      <Dialog open={isOrderDialogOpen} onOpenChange={setIsOrderDialogOpen}>
        <DialogContent className="sm:max-w-[500px]">
          <DialogHeader>
            <DialogTitle>Solicitar Servicio</DialogTitle>
            <DialogDescription>
              Completa los datos para solicitar tu servicio de costura
            </DialogDescription>
          </DialogHeader>
          <div className="space-y-4">
            <div className="grid grid-cols-2 gap-4">
              <div>
                <Label htmlFor="client_name">Nombre completo</Label>
                <Input
                  id="client_name"
                  value={orderForm.client_name}
                  onChange={(e) => setOrderForm(prev => ({ ...prev, client_name: e.target.value }))}
                  placeholder="Tu nombre"
                />
              </div>
              <div>
                <Label htmlFor="client_phone">Teléfono</Label>
                <Input
                  id="client_phone"
                  value={orderForm.client_phone}
                  onChange={(e) => setOrderForm(prev => ({ ...prev, client_phone: e.target.value }))}
                  placeholder="Tu teléfono"
                />
              </div>
            </div>
            
            <div>
              <Label htmlFor="services">Servicios</Label>
              <Select
                value={orderForm.services[0] || ''}
                onValueChange={(value) => setOrderForm(prev => ({ ...prev, services: [value] }))}
              >
                <SelectTrigger>
                  <SelectValue placeholder="Selecciona un servicio" />
                </SelectTrigger>
                <SelectContent>
                  {services.map((service) => (
                    <SelectItem key={service.id} value={service.id}>
                      {service.name} - ${service.base_price}
                    </SelectItem>
                  ))}
                </SelectContent>
              </Select>
            </div>

            <div>
              <Label htmlFor="delivery_date">Fecha de entrega preferida</Label>
              <Input
                id="delivery_date"
                type="date"
                value={orderForm.delivery_date}
                onChange={(e) => setOrderForm(prev => ({ ...prev, delivery_date: e.target.value }))}
              />
            </div>

            <div>
              <Label htmlFor="notes">Notas adicionales</Label>
              <Textarea
                id="notes"
                value={orderForm.notes}
                onChange={(e) => setOrderForm(prev => ({ ...prev, notes: e.target.value }))}
                placeholder="Describe detalles específicos de tu solicitud"
                rows={3}
              />
            </div>

            <Button onClick={handleCreateOrder} className="w-full">
              Enviar Solicitud
            </Button>
          </div>
        </DialogContent>
      </Dialog>
    </div>
  );

  // Employee View Component
  const EmployeeView = () => (
    <div className="p-6 bg-gray-50 min-h-screen">
      <div className="max-w-7xl mx-auto">
        <div className="mb-8">
          <h1 className="text-3xl font-bold text-gray-900 mb-2">Panel de Administración</h1>
          <p className="text-gray-600">Gestiona pedidos, servicios y el inventario de tu taller</p>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Total Pedidos</p>
                  <p className="text-2xl font-bold text-gray-900">{stats.total_orders || 0}</p>
                </div>
                <ShoppingBag className="h-8 w-8 text-blue-600" />
              </div>
            </CardContent>
          </Card>
          
          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Pendientes</p>
                  <p className="text-2xl font-bold text-amber-600">{stats.pending_orders || 0}</p>
                </div>
                <Clock className="h-8 w-8 text-amber-600" />
              </div>
            </CardContent>
          </Card>
          
          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Completados</p>
                  <p className="text-2xl font-bold text-green-600">{stats.completed_orders || 0}</p>
                </div>
                <CheckCircle className="h-8 w-8 text-green-600" />
              </div>
            </CardContent>
          </Card>
          
          <Card>
            <CardContent className="p-6">
              <div className="flex items-center justify-between">
                <div>
                  <p className="text-sm font-medium text-gray-600">Servicios</p>
                  <p className="text-2xl font-bold text-purple-600">{stats.total_services || 0}</p>
                </div>
                <Scissors className="h-8 w-8 text-purple-600" />
              </div>
            </CardContent>
          </Card>
        </div>

        <Tabs defaultValue="orders" className="space-y-6">
          <TabsList className="grid w-full grid-cols-4">
            <TabsTrigger value="orders" className="flex items-center space-x-2">
              <ShoppingBag className="h-4 w-4" />
              <span>Pedidos</span>
            </TabsTrigger>
            <TabsTrigger value="services" className="flex items-center space-x-2">
              <Scissors className="h-4 w-4" />
              <span>Servicios</span>
            </TabsTrigger>
            <TabsTrigger value="materials" className="flex items-center space-x-2">
              <Package className="h-4 w-4" />
              <span>Materiales</span>
            </TabsTrigger>
            <TabsTrigger value="gallery" className="flex items-center space-x-2">
              <Star className="h-4 w-4" />
              <span>Galería</span>
            </TabsTrigger>
          </TabsList>

          {/* Orders Tab */}
          <TabsContent value="orders" className="space-y-4">
            <Card>
              <CardHeader>
                <CardTitle>Gestión de Pedidos</CardTitle>
                <CardDescription>
                  Administra el estado de los pedidos de tus clientes
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {orders.map((order) => (
                    <div key={order.id} className="flex items-center justify-between p-4 border rounded-lg">
                      <div className="flex-1">
                        <div className="flex items-center space-x-3 mb-2">
                          <h3 className="font-semibold">{order.client_name}</h3>
                          <Badge className={getStatusColor(order.status)}>
                            <div className="flex items-center space-x-1">
                              {getStatusIcon(order.status)}
                              <span className="capitalize">{order.status}</span>
                            </div>
                          </Badge>
                        </div>
                        <p className="text-sm text-gray-600 mb-1">
                          Servicios: {order.service_names.join(', ')}
                        </p>
                        <p className="text-sm text-gray-500">
                          Total: ${order.total_amount} | Creado: {new Date(order.created_at).toLocaleDateString()}
                        </p>
                        {order.notes && (
                          <p className="text-sm text-gray-600 mt-1 italic">Notas: {order.notes}</p>
                        )}
                      </div>
                      <div className="flex space-x-2">
                        <Select
                          value={order.status}
                          onValueChange={(value) => updateOrderStatus(order.id, value)}
                        >
                          <SelectTrigger className="w-[140px]">
                            <SelectValue />
                          </SelectTrigger>
                          <SelectContent>
                            <SelectItem value="pending">Pendiente</SelectItem>
                            <SelectItem value="in_progress">En Proceso</SelectItem>
                            <SelectItem value="completed">Completado</SelectItem>
                            <SelectItem value="cancelled">Cancelado</SelectItem>
                          </SelectContent>
                        </Select>
                      </div>
                    </div>
                  ))}
                  {orders.length === 0 && (
                    <p className="text-center text-gray-500 py-8">No hay pedidos disponibles</p>
                  )}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Services Tab */}
          <TabsContent value="services" className="space-y-4">
            <Card>
              <CardHeader>
                <CardTitle>Servicios Disponibles</CardTitle>
                <CardDescription>
                  Catálogo completo de servicios de costura
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {services.map((service) => (
                    <Card key={service.id} className="border">
                      <div className="aspect-video overflow-hidden rounded-t-lg">
                        <img 
                          src={service.image_url} 
                          alt={service.name}
                          className="w-full h-full object-cover"
                        />
                      </div>
                      <CardContent className="p-4">
                        <div className="flex items-center justify-between mb-2">
                          <Badge variant="secondary">
                            {getCategoryName(service.category)}
                          </Badge>
                          <span className="font-bold text-green-600">${service.base_price}</span>
                        </div>
                        <h3 className="font-semibold mb-1">{service.name}</h3>
                        <p className="text-sm text-gray-600 mb-2">{service.description}</p>
                        <p className="text-xs text-gray-500">Duración: {service.duration_days} días</p>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Materials Tab */}
          <TabsContent value="materials" className="space-y-4">
            <Card>
              <CardHeader>
                <CardTitle>Inventario de Materiales</CardTitle>
                <CardDescription>
                  Control de stock de telas y suministros
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="space-y-4">
                  {materials.map((material) => (
                    <div key={material.id} className="flex items-center justify-between p-4 border rounded-lg">
                      <div className="flex-1">
                        <h3 className="font-semibold">{material.name}</h3>
                        <p className="text-sm text-gray-600">{material.description}</p>
                        <div className="flex items-center space-x-4 mt-1">
                          <span className="text-sm text-gray-500">
                            Stock: {material.stock_quantity} {material.unit}
                          </span>
                          <span className="text-sm font-medium text-green-600">
                            ${material.price_per_unit}/{material.unit}
                          </span>
                          {material.supplier && (
                            <span className="text-sm text-gray-500">
                              Proveedor: {material.supplier}
                            </span>
                          )}
                        </div>
                      </div>
                      <Badge variant={material.stock_quantity < 10 ? "destructive" : "secondary"}>
                        {material.stock_quantity < 10 ? "Stock Bajo" : "Disponible"}
                      </Badge>
                    </div>
                  ))}
                  {materials.length === 0 && (
                    <p className="text-center text-gray-500 py-8">No hay materiales registrados</p>
                  )}
                </div>
              </CardContent>
            </Card>
          </TabsContent>

          {/* Gallery Tab */}
          <TabsContent value="gallery" className="space-y-4">
            <Card>
              <CardHeader>
                <CardTitle>Galería de Trabajos</CardTitle>
                <CardDescription>
                  Portafolio de trabajos realizados
                </CardDescription>
              </CardHeader>
              <CardContent>
                <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                  {gallery.map((item) => (
                    <Card key={item.id} className="border">
                      <div className="aspect-square overflow-hidden rounded-t-lg">
                        <img 
                          src={item.image_url} 
                          alt={item.title}
                          className="w-full h-full object-cover"
                        />
                      </div>
                      <CardContent className="p-4">
                        <div className="flex items-center justify-between mb-2">
                          <Badge variant="outline">
                            {getCategoryName(item.category)}
                          </Badge>
                        </div>
                        <h3 className="font-semibold mb-1">{item.title}</h3>
                        <p className="text-sm text-gray-600">{item.description}</p>
                      </CardContent>
                    </Card>
                  ))}
                </div>
              </CardContent>
            </Card>
          </TabsContent>
        </Tabs>
      </div>
    </div>
  );

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Navigation */}
      <nav className="bg-white shadow-sm border-b sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-6">
          <div className="flex items-center justify-between h-16">
            <div className="flex items-center space-x-3">
              <Scissors className="h-8 w-8 text-amber-600" />
              <span className="text-xl font-bold text-gray-900">Atelier Costura</span>
            </div>
            <div className="flex items-center space-x-4">
              <Tabs value={activeView} onValueChange={setActiveView} className="w-auto">
                <TabsList className="grid w-full grid-cols-2">
                  <TabsTrigger value="client" className="flex items-center space-x-2">
                    <User className="h-4 w-4" />
                    <span>Clientes</span>
                  </TabsTrigger>
                  <TabsTrigger value="employee" className="flex items-center space-x-2">
                    <BarChart3 className="h-4 w-4" />
                    <span>Empleados</span>
                  </TabsTrigger>
                </TabsList>
              </Tabs>
            </div>
          </div>
        </div>
      </nav>

      {/* Main Content */}
      {activeView === 'client' ? <ClientView /> : <EmployeeView />}
      
      <Toaster position="top-right" />
    </div>
  );
}

export default App;