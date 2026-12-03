protected void filterPosts(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameterValues("search")[0];
    List<?> res = em.createQuery("FROM Student u WHERE u.title = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}