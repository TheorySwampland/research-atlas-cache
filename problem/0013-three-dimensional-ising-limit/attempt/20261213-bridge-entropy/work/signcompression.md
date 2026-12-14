# 用随机符号把单层位移的对数余量提高为正幂

沿用[位移稿 (1)–(12)](clockplane.md)及该稿全部候选输入。保留其 $J_S,Q_A,a,R_i$ 记法，$m$ 为预测距离。这里 $J_S$ 是预测乘积。得到对所有历史、全序和有界远端一致的
$$
 \boxed{\begin{aligned}
    |Q_A(F,G)-a(A-i)R_i(F,G)|&\le C_B m^{-3-\delta},\\
    \left|J_S-J_\varnothing-\sum_{i\in S}a(A_i-i)R_i\right|
                                           &\le C_B m^{-1-\delta} .
 \end{aligned}}                                                      \tag{1}
$$
$\delta>0$ 可逐式缩小。读数如位移稿第 6 节，允许有号及随 $m$ 改变。以下均为纸面候选。

## 1　不按历史的个数付费

先取 $A\subset D_L(i)$。令 $\alpha$ 遍历 $\eta_A$ 图样，$p_\alpha=\Pr(\alpha\mid\xi)$，$m_\alpha=E[\eta_i\mid\xi,\alpha]$，$\Gamma$ 为给定平底 $\xi$ 的协方差。取
$$
       Y_\alpha=\mathbf1_\alpha(\eta_i-m_\alpha),\qquad
       Q_A=\sum_\alpha E\frac{\Gamma(Y_\alpha,F)\Gamma(Y_\alpha,G)}
                                      {p_\alpha(1-m_\alpha^2)} .
$$
$L\ll D\ll m$。把 $p_\alpha,m_\alpha$ 换成半径 $D$ 正半盒固定外壁、使用原来的内侧底面图样算出的 $p_\alpha^0,m_\alpha^0$。有
$$
   |\log(p_\alpha^0/p_\alpha)|+|m_\alpha^0-m_\alpha|
                 \le C L^2 D^{-\zeta}=:\epsilon .
$$
按位移稿第 5 节逐站使用去实场单臂即可。要求 $\epsilon\le1/2$。令 $b$ 为在给定底面下半径 $2L$ 和 $m/4$ 两道半壁的最大对数交叉比。按该稿 (4)，$E b^2\lesssim(L/m)^3$，且 $b$ 一致有界。这里固定比例按远端最低高度稍作调整。由分隔，两壁之间的相对密度与一至多相差 $Cb$，故对 $Y_\alpha$、$\mathbf1_\alpha$ 以及相应替换量均有
$$
         |\Gamma(Y_\alpha,F)|\le C p_\alpha b .
$$
实际用的是近端一次范数而非上确界。于是整个更换误差至多
$C\epsilon (L/m)^3$，因为分子有两个 $p_\alpha$，分母只消去一个。

以独立公平符号 $\varepsilon_\alpha$ 构造近端
$$
 U_\varepsilon=\sum_\alpha\varepsilon_\alpha\,
     \frac{E[(\eta_i-m_\alpha^0)\mathbf1_\alpha\mid \xi,\mathcal W]}
          {\sqrt{p_\alpha^0(1-(m_\alpha^0)^2)}} ,
$$
$\mathcal W$ 是半径 $4L$ 的正半壁。因最近邻分隔，分子只读该壁和内部底面。整个读数在半径 $2D$ 内。固定底面图样和这道壁后，系数的绝对值至多 $C\sqrt{p_\alpha}$，因为固定比相对赔率给 $\Pr(\alpha\mid\xi,\mathcal W)\le C p_\alpha$。所以
$$
             E_\varepsilon e^{t U_\varepsilon}\le e^{C t^2}
                           \qquad(t\in\mathbb R) .
$$
平方系数和只花常数。先对外端使用分隔，再按符号正交，换过的整个 $Q_A$ 恰为
$$
                E_\varepsilon E[
                     \Gamma(U_\varepsilon,F)\Gamma(U_\varepsilon,G)] .
$$
将 $U_\varepsilon$ 截到 $\pm C_0\sqrt{\log m}$，由于每个图样都有上述符号尾界，积分符号后误差至多 $m^{-10}$，$C_0$ 充分大。具体地每个协方差差用二倍的截断尾条件一次矩，另一个协方差在符号及原律下有界二次矩，应用 Cauchy 即可。不需要一个符号表对所有图样同时成功。

## 2　使用一次平均秩一

对每个截断符号表使用结果库候选
$\texttt{annealed-covariance-product-rank-one}$，近半径 $2D$，远参考半径 $\lfloor m/(8M)\rfloor$，再平均符号。固定放大倍数 $M$ 如位移稿。对 $Q_A,R_i$ 两行和 $(F,G),(H_m,H_m),(H_{m'},H_{m'})$ 三列，$m\le m'\le2m$，得到同一秩一表加绝对误差
$$
      C\left[L^5 D^{-\zeta}m^{-3}
            +(\log m)(D/m)^{3+\zeta'}+m^{-10}\right] .
$$
这是因为远因子与符号表无关。取 $D=\lfloor m^b\rfloor$，$0<b<\zeta'/(3+\zeta')$，$L\le m^a$，$0<a<\min(b,b\zeta/5)$，即有 $O(m^{-3-\delta})$。由位移稿 (6)、(10)，两行原值至多 $C m^{-3}$，参考项有同阶正下盖。取行列式并按倍数求和，得到
$Q_A=a(A-i)R_i+O(m^{-3-\delta})$。这里比较更大尺度时保持 $A$ 不动，$L\le m^a$ 始终满足。对任意 $A$ 用位移稿 (7) 截至 $\lfloor m^a\rfloor$，由该稿系数的连续模去截断。求和时在 $|i|\le m^{1+\delta/4}$ 内用新余量，外端用 $C_B(m+|i|)^{-3}$ 的尾，即得 (1)。

## 3　长周期及随机形状

若 $S$ 有边长 $l$ 的方形周期胞，用固定字典序，$h(S)$ 仍由位移稿 (12) 确定。有共同 $\epsilon,\delta'>0$，对所有 $l\le m^\epsilon$，
$$
           J_S-J_\varnothing
         =h(S)(J_{\mathbb Z^2}-J_\varnothing)+O_B(m^{-1-\delta'}).
                                                                    \tag{2}
$$
确实位移稿 (11) 只需对两个单位格向量使用，胞内任意位移用 $O(l)$ 次相加。在 $m^{1+\epsilon}$ 盒内整胞取平均付 $O_B(m^{-1+3\epsilon-\eta_0})$，取 $3\epsilon<\eta_0$；盒子取整胞并集，外端代价 $O_B(m^{-1-\epsilon})$。再用 (1) 对整面比较。

还允许平面平移作用下平稳遍历的随机集 $S$，不要求独立。它与 Ising 自旋无关，先选定图样再作实验。记 $P$ 为字典序过去，取
$$
        h_{\rm av}=\frac{E_S[\mathbf1_{0\in S} a(P\cap S)]}{a(P)} .
$$
则 (2) 换成 $h_{\rm av}$ 后，误差乘 $m$ 在图样的**一次均值**下趋零，对全部指定有界远端一致。固定大 $K$ 先限于 $Km$ 盒内，再取边长 $\lfloor m^\epsilon\rfloor$ 的胞，胞内将 $R_i$ 换为均值仍只付严格余幂。胞系数均值减期望的绝对值的期望与胞位置无关，且由均方遍历定理趋零。乘 $R_i$ 上盖并求和给 $o_K(1/m)$；外端为 $O_B(1/(Km))$。均方遍历在这里可直接按两个交换平移的联合谱，两个几何均值乘积有界并趋于共同不动空间投影。故无需假设图样混合速度。这仍然只是一层的陈述，不能把 (2) 的系数当成[有效速度](stairtime.md)的多步答案。
