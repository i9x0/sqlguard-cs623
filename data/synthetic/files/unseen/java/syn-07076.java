protected void queryDb(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String input = request.getParameter("pid");
    List<?> res = em.createQuery("FROM Payment u WHERE u.score = :v").setParameter("v", input).getResultList();
    response.getWriter().println("ok");
}