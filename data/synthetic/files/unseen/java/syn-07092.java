protected void fetchOrders(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // fetch rows
    String input = request.getParameterValues("search")[0];
    List<?> res = em.createQuery("FROM Account u WHERE u.title = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}