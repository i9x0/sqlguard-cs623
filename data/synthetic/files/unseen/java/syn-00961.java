protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameterValues("uid")[0];
    List<?> res = em.createQuery("FROM Post u WHERE u.id = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}