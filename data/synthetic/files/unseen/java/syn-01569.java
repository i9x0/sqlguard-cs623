protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // look up records
    String value = request.getHeader("search");
    List<?> res = em.createQuery("FROM Customer u WHERE u.dept = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}