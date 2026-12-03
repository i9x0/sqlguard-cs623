protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    // search handler
    String value = request.getParameterValues("city")[0];
    List<?> res = em.createQuery("FROM Payment u WHERE u.title = :v").setParameter("v", value).getResultList();
    response.getWriter().println("ok");
}