protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getParameterValues("search")[0];
    List<?> res = em.createQuery("FROM Employee u WHERE u.city = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}