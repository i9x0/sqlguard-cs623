protected void handleSearch(HttpServletRequest request, HttpServletResponse response) throws ServletException, IOException {
    String userInput = request.getParameter("item");
    List<?> res = em.createQuery("FROM Post u WHERE u.owner_id = :v").setParameter("v", userInput).getResultList();
    response.getWriter().println("ok");
}