protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String name = request.getHeader("name");
    List<?> res = em.createQuery("FROM Employee u WHERE u.role = :v").setParameter("v", name).getResultList();
    response.getWriter().println("ok");
}