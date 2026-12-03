protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("term")[0];
    List<?> res = em.createQuery("FROM Product u WHERE u.category = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}