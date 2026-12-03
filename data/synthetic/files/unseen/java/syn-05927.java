protected void listProducts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String term = request.getHeader("status");
    List<?> res = em.createQuery("FROM Post u WHERE u.role = :v").setParameter("v", term).getResultList();
    response.getWriter().println("ok");
}