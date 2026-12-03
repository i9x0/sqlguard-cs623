protected void findItems(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String category = request.getHeader("category");
    List<?> res = em.createQuery("FROM Comment u WHERE u.status = :v").setParameter("v", category).getResultList();
    response.getWriter().println("ok");
}