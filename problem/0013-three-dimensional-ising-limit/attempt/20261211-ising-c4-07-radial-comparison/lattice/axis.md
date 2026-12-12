# 两根零旋转的连续部分及单轴余部

ising-07，Lacia。取[固定抛物线](parabola.md)与[内部群实现](internal.md)的同一能量紧空间 $\mathcal L$、局域列全局代数 $\mathfrak B$、锐方向的剖面荷 $H'_{n,g}$ 以及相同的原列协变前提。此页 $U_j$ 为原列连通 Lorentz 群表示，$U$ 为逐项作用，后者在整个 $\mathcal L$ 上无需强连续。记 $R_{\rm c}$ 为[内部群实现 (1)](internal.md)中 $\mathcal L_{\rm c}$ 的投影，$R_n$ 投到只对保持光轴 $n$ 的一参数零旋转 $u_n$ 有原列一致连续模的空间，即
$$
        \lim_{r\downarrow0}\lim_{\mathcal U}
              \sup_{|t|\le r}\big\|(U_j(u_n(t))-1)\xi_j\big\|=0 .
$$

## 正交分解

对任意不同光轴 $m,n$ 有
$$
 \boxed{\qquad P_n\le R_n,\qquad
                  R_n R_m=R_m R_n=R_{\rm c} .\qquad}               \tag{1}
$$
因此各 $E_n=R_n-R_{\rm c}$ 两两正交。特别地
$$
     P_n\mathcal L\cap P_m\mathcal L=\mathcal T,\qquad
     P_n P_m=P_n R_{\rm c} P_m ,                                   \tag{2}
$$
其中 $\mathcal T$ 是[内部群实现 (7)](internal.md)的全轴公共空间。这里尚未使用或证明 $P_n$ 保持 $\mathcal L_{\rm c}$。

先说明一参数平均的强极限。取光滑紧支非负 $f$，积分一，$f_\delta(t)=\delta^{-1}f(t/\delta)$。令
$$
      S_{n,\delta}
          =\Big[\int f_\delta(t)\,U_j(u_n(t))\,dt\Big] .
$$
紧参数范围把同一有界能带送入另一共同有界能带，故算子在 $\mathcal L$ 上有定义。核的一次范数平移差给出像及伴随像都在 $R_n\mathcal L$，故在正交补为零。在 $R_n\mathcal L$ 上按定义强趋恒等，从而 $S_{n,\delta}\to R_n$ 强收敛。原网生成元为 $G_n=bY$，与 $b,Q_n$ 强交换，$G_n^2\le bQ_n$，故 $Q_n$ 谱紧加上能量紧性蕴含上述一致连续模。得第一式。

适配 $\mathrm{SL}_2(\mathbb R)$ 坐标，使两群各为上、下三角，容许各自参数作非零常数倍伸缩。群乘积为
$$
         u(t)l(s)u(r)
                 =\begin{pmatrix}1+ts&t+r+tsr\\s&1+sr\end{pmatrix}.
$$
在 $s\ne0$ 处，矩阵的左下、左上、右下三个系数光滑恢复 $(s,t,r)$。故三个光滑紧支核的乘积测度推前到连通 Lorentz 群后有紧支 $L^1$ 密度，$s=0$ 不携带质量，商去 $\{\pm1\}$ 不改变绝对连续性。由群上的一次范数平移连续性，
$$
              \operatorname{ran}(S_{n,\delta} S_{m,\rho} S_{n,\sigma})
                             \subset\mathcal L_{\rm c} .
$$
三因子一致有界，取强极限得 $R_nR_mR_n$ 的像落在 $\mathcal L_{\rm c}$，而它在此空间为恒等。故 $R_nR_mR_n=R_{\rm c}$，取 $R_m R_n$ 的模平方得 (1)。由 (1) 和内部群实现 (7) 得 (2)。这也说明单轴原列一致连续模与光轴扰动后的连续模同时成立时，不需另验证其余 Lorentz 参数。

## 异轴的定点读数

每个 $R_n$ 约化 $\mathfrak B$ 及全部物理平移。前者按[固定抛物线稿末段](parabola.md#从几乎处处方向回到原轴)取群磨光后用局部正规性，后者由前向锥和能量紧性。对任一实 $g\in C_0(\mathbb R)$，
$$
 \boxed{\begin{aligned}
  & R_n,\ P_n \text{ 约化每个 }H'_{m,g}\quad(\text{允许 }m=n),\\
  & H'_{m,g}|_{R_n\mathcal L}\text{ 从属于 }\mathfrak B|_{R_n\mathcal L}
                                            \quad(m\ne n).
 \end{aligned}}                                                     \tag{3}
$$
异轴限制只用于从属。没有用一根固定轴的零旋转来改变该轴本身。

固定 $m\ne n$，写 $u_n(s)m=c(s)m(s)$，其中 $m(s)$ 的时间分量归一且 $c(s)>0$。在 $s=0$ 附近，角度 $\vartheta(s)$ 是光滑坐标，因射影直线上非平凡零旋转只固定 $n$，在补集的仿射坐标中是平移。设
$$
          A_{j,s}=c(s)H_{j,m(s),g}
                  =U_j(u_n(s))H_{j,m,g}U_j(u_n(s))^* .
$$
对同一物理有界能带内的一致有界输入 $\eta_j$，在一段足够短的固定开区间 $I$ 内有
$$
 \lim_{d\downarrow0}\sup_j\sup_{|h|\le d}
           \int_I\|(A_{j,s+h}-A_{j,s})\eta_j\|^2ds=0 .             \tag{4}
$$
先令 $\widehat g$ 光滑紧支离零，再在标准对向法向动量上作固定磨光。由[角频尾 (1)](../massless/angle.md)，加宽片内的角函数在任一 $0<\gamma<1/4$ 的 $H^\gamma$ 范数有统一上盖。乘 $c(s)$ 和光滑坐标换元保留局部上盖，可直接对二次差商积分用区间上的双向 Lipschitz 估计。得磨光版 (4)。如[内部群实现 (2)](internal.md#连续部分上的定点从属)用法向半阶图上盖对这些输入和全角一致去磨光，再以剖面上确界逼近给 (4)。此处没有要求所用磨光在 $u_n(s)$ 下不变。

若 $\eta=[\eta_j]\in R_n\mathcal L$ 且代表在共同物理带，则
$$
 \|(A_{j,s+h}-A_{j,s})\eta_j\|
         =\|(A_{j,h}-A_{j,0})U_j(u_n(-s))\eta_j\| .
$$
两侧算子对共同能带有统一界。对 $|s|\le r$ 积分，在右端把旋转后的输入换回原输入，误差由其一致连续模控制。用 (4) 先取超滤极限，再送 $d\downarrow0$，最后 $r\downarrow0$，得 $A_{j,h}\eta_j$ 在 $h=0$ 的原列一致连续模。又由群共轭知 $H'_{m,g}\eta\in R_n\mathcal L$。在 $b_m$ 有界带内以共同物理能带穷尽，得约化。

在有限多枚上述输入上，可用固定光滑角平均同时逼近原轴读数，再依[两端图逼近](../massless/affiliation.md#两端图逼近)以有界自伴局域列逼近。按内部群实现稿的核与换槽论证得异轴从属。因 $P_n\le R_n$ 且 $P_n\in\mathfrak B'$，这给异轴时 $P_n$ 的约化结论。同轴时原网 $G_n,Q_n,H_{n,g}$ 强对易，取 $S_{n,\delta}$ 与光滑抛物线谱截断的强极限即可。得 (3)。

## 余部的矩阵元

若 $\xi\in E_n\mathcal L$，则每个将 $n$ 送去异轴的固定群元 $g$ 都满足
$$
       \langle\eta,U(g)\xi\rangle=0
                   \qquad (\eta\in R_n\mathcal L).                 \tag{5}
$$
这由 $U(g)E_nU(g)^*=E_{gn}$ 与 (1) 直接得到。对任意固定向量，仅至多可数多个 $E_n$ 分量非零。特别一枚 $P_n$ 谱紧向量即使未验证原列全群一致连续模，只要在极限空间中沿某列 $g_k\to1,\ g_kn\ne n$ 有 $\langle\xi,U(g_k)\xi\rangle\to\|\xi\|^2$，就必有 $\xi\in\mathcal L_{\rm c}$，故 $\xi\in\mathcal T$。此项只用 (5) 分开 $R_{\rm c}$ 与 $E_n$。没有一般地从超积群元的连续性推回原列连续性。
