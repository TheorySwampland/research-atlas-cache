# 在同一切线上消掉整份自旋二谱

ising-max-10，Lacia。采用 t16w [两份质量谱 (4)–(6)](../../20261211-conformal-locality/choice/comparison/mass.md)（Git blob 126e1edc）和[单距离迹判据](../../20261211-conformal-locality/stress/trace.md)（f2a203cd），以及[方格的行 Fourier 极限 (3)–(4)](peak.md)（a04c4438）和各自候选输入。本页不取不变测度。题定三维最近邻、单位耦合、精确临界、零场无限体积自由态。

## 连续行和

取一枚实际切线 $X$，$T$ 为平移 Ward 规范。令
$$
   C(u,r)=\langle T_{12}(0)T_{12}(u e_2+r e_3)\rangle,\quad
   H(k,r)=\int_{\mathbb R}e^{iku} C(u,r)\,du,\qquad
   h(r)=H(0,r),\quad j(r)=\int_{\mathbb R}u^2 C(u,r)\,du .
$$
注意 $j$ 在本页是横向二阶矩。若 $\rho_0$ 是上述 t16w 规范的迹谱，置 $F_0(q)=\int_{m<q}\sqrt{q^2-m^2}\,d\rho_0(m)$。对每个 $r>0$，
$$
 \boxed{\quad
        3r^2 j(r)+\int_r^\infty (t^3-4r^3)h(t)\,dt
               =-\frac{3r^2}{4\pi}\int_0^\infty e^{-rq}F_0(q)\,dq .
       \quad}                                                       \tag{1}
$$
所以左边**每条非固定切线在每个距离严格负**，任一距离为零即整场固定。各项绝对收敛，$|j(r)|\le Cr^{-3},\,h(r)\le Cr^{-5}$。$h$ 非负，实际严格正。

## 证明

令 $\lambda>0$，
$$
 \begin{split}
    A(\lambda)&=\int_{m^2<\lambda}
                   \frac{m^2}{\sqrt{\lambda-m^2}}\,d\rho_2(m),\qquad
    B(\lambda)=\int_{m^2<\lambda}
                   \frac{1}{\sqrt{\lambda-m^2}}\,d\rho_2(m),\\
    F(\lambda)&=\int_{m^2<\lambda}\sqrt{\lambda-m^2}\,d\rho_2(m),
                     \qquad I(q)=q^2 A(q^2).
 \end{split}
$$
前两者按局部可积函数读。由三维 Fourier 公式，设 $a=k^2$，$E=\sqrt{p^2+m^2+a}$，则
$$
       H(k,r)=\int_{\mathbb R}\frac{dp}{2\pi}\int
         \frac{e^{-rE}}{2E}
           \left[(p^2+m^2)(a+m^2)\,d\rho_2(m)
                       +\frac14 p^2 a\,d\rho_0(m)\right].           \tag{2}
$$
这里 $p$ 是第一轴动量。$12,12$ 分量的自旋二乘子只留 $L_{11}L_{22}$，在第三轴动量取 $iE$ 得所写乘积。可用质量截断先对第三轴作逆变换，时间导数作用在 $e^{-rE}/(2E)$ 上，因 $r>0$ 无接触贡献。撤截断可在 $r$ 内紧段按 $\rho_i([0,M])\le CM$ 及指数支配。由自旋二固定倍率质量下盖，$h(r)>0$。

在两侧 $p$ 分别取 $q=\sqrt{p^2+m^2}$，合并即得
$$
       2\pi H(k,r)
       =\int_0^\infty e^{-r\sqrt{q^2+a}}\frac{q}{\sqrt{q^2+a}}
            \left[I(q)+a q^2 B(q^2)+\frac a4 F_0(q)\right]dq .      \tag{3}
$$
由 $2 F'=B,\ A=\lambda B-F$，有
$$
       q^2B(q^2)= I(q)/q^2+
                         q\int_0^q I(s)s^{-4}\,ds .
$$
确实右侧第二项为 $F(q^2)$，把 $F(q^2)/q$ 求导即可，原点极限为零。对 (3) 在 $a=0$ 取右导数。$I$ 项的差商以 $C e^{-rq}(q^{-2}+r/q) I(q)$ 支配，另两项直接单调或支配。小端 $\int_0^u B(q^2)dq$ 可换序按 $\int_{m}^u(q^2-m^2)^{-1/2}dq\le C+\log(u/m)$ 和质量界估计，$A(q^2)\le q^2 B(q^2)$。故不需质量密度有界。

$H$ 在 $a=0$ 的右导数为 $-j(r)/2$。用 $2\pi h(r)=\int_0^\infty e^{-rq} I(q)dq$，自旋二对右导数的贡献为
$$
 \begin{split}
 &\frac1{2\pi}\int_0^\infty e^{-rq} I(q)
           \left[\frac1{2q^2}-\frac r{2q}
                    +\frac1{rq^3}+\frac1{r^2 q^4}\right]dq\\
 &=\int_r^\infty h(t)
       \left[\frac{t-r}{2}-\frac r2
           +\frac{(t-r)^2}{2r}+\frac{(t-r)^3}{6r^2}\right]dt
       =\frac1{6r^2}\int_r^\infty(t^3-4r^3)h(t)dt .
 \end{split}
$$
第一行末两项由 $\int_q^\infty s e^{-rs}ds=e^{-rq}(q/r+1/r^2)$。加上迹谱的 $\int e^{-rq} F_0(q)dq/(8\pi)$ 即得 (1)。严格性按 t16w 迹判据及质量谱的唯一性，无需知道自旋二谱的密度。

## 只用原格

令 $L(m,R),H_R(0)=\sum_m L(m,R)$ 为峰稿的格上量。写
$$
    Z_R=\frac{
       3 R^2\sum_m m^2 L(m,R)
        +\sum_{n\ge R}(n^3-4R^3)H_n(0)}
                         {R^5 L(0,R)} .
$$
沿实现 $X$ 的每条整数列，
$$
 \boxed{\qquad
          Z_R\longrightarrow
                 -\frac{3}{4\pi t_X(1)}
                             \int_0^\infty e^{-q}F_0(q)dq .
        \qquad}                                                      \tag{4}
$$
分母在同一条列上真实定标。第一项由峰稿 (4) 后的二阶矩收敛。若 $n/R\to t\ge1$，则 $H_n(0)/(R L(0,R))\to h(t)/t_X(1)$，用[基本方格 (1)](face.md)的同一传递，分离位置从 $(u,1)$ 移到 $(u,t)$。由峰稿 (3) 的证明，
$$
     |L(m,n)|/L(0,R)\le C_\epsilon
             \big(\max(n,|m|)/R\big)^{-6+\epsilon}\qquad(n\ge R).
$$
故行和除上述分母有 $C_\epsilon t^{-5+\epsilon}$ 上盖，取 $\epsilon<1$ 即可乘三次权。由 Riemann 求和得到 (4)。

因此完整 Comparator C 等价于 $\liminf_R Z_R\ge0$。所有列均有上极限至多零，在**任一条非固定切线的实现列**上普通极限严格负。若得到所求下盖，按[基本方格](face.md)所引 07 选择等候选输入，固定正高斯窗以真实标准差倒数作确定正归一，全部正实格距弱趋同一非零极限律，全部实 Schwartz 混合矩趋这份律的对应矩，另任正确定归一的非零弱子列也必是它的正常数倍。未另假定后者矩收敛，未要求纯幂。本文没有证明原格下盖。
