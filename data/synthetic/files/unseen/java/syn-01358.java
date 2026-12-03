protected void report(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String value = request.getHeader("name");
    List<?> res = em.createQuery("FROM Invoice u WHERE u.username = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}