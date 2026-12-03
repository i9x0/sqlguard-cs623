protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String term = request.getParameterValues("term")[0];
    List<?> res = em.createQuery("FROM Account u WHERE u.dept = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}