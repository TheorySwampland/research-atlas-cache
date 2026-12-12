# 单一有限热时的 Jensen 上盖与严格性

Lacia，ising-07。固定题定模型的任一实际切线 $X$，$K_X(1)=1$。采用 t16w [磁质量与长度支撑 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)、[相反长度指数 (1)–(2)](opposite.md)及各自候选前提。与 03 [无穷截口 (1)–(3)](../../20261211-ising-c4-03-even-channel/balance/criterion.md)使用同一种对数平均原理。本页只用**任意一个有限正热时**。在证明严格性时不需要动量入口或整锥标准投影。

## 结论

记 $L=\Lambda^2$，$I$ 为单磁嵌入，沿用 $K_X(r)=(2\pi/r)\int e^{-mr}d\rho_X(m)$。为免与平方范数的热时混淆，用
$$
       n_X(t)=\int e^{-tm^2}d\rho_X(m),\quad
       u_t=I[e^{-tm^2}],\qquad
       G_{s,X}(t)=\|e^{s L/(4t)}u_t\|^2
                        \quad (t>0,\ 0<s<1).
$$
因此 $\|u_t\|^2=n_X(2t)$，$G_{1/2,X}(t)$ 是[前稿](opposite.md)在 $q=1/(4t)$ 的 $G(q)$。取 $b=1-s$，$Y$ 服从标准 Cauchy 律，$Z=-\log(b^2+s^2Y^2)$。则 $\mathbb E Z=0$ 且
$$
 \boxed{\qquad
         G_{s,X}(t)\ \le\
             \exp \mathbb E\log n_X(2bt e^Z).
       \qquad}                                                      \tag{1}
$$
只要一枚 $t,s$ 取等，$X$ 就是整场尺度固定点。反过来固定点上每一枚参数取等。

特别 $s=1/2$ 时 $e^Z$ 是 $4\cos^2 u$，$u$ 在 $(0,\pi/2)$ 均匀。令 $a_X(q)=2^{2\Delta+1}A_{2\Delta,X}(q)$ 为[倍率矩阵](matrix.md)所用的任一比较指数。则
$$
    \boxed{\quad
        4G_{1/2,X}(1/(4q))\ \le\
            4\exp\left(\frac2\pi\int_0^{\pi/2}
                     \log n_X(\cos^2 u/q)\,du\right)
                                      \ \le\ a_X(q).
          \quad}                                                    \tag{2}
$$
第二个不等式是在 $n_X(\cos^2u/q)$ 的对数内另乘 $(4\cos^2u)^{\Delta-1/2}$ 后作 Jensen，因 $\mathbb E Z=0$。这把 10 [实磁源 (4)–(5)](../../20261211-ising-c4-10-replica-coupling/orbit/green.md)下界中的最小分母缩到一份没有比较指数的磁谱积分，见[前稿 (1)](opposite.md)。上述结论还没有证明 (1) 的反向。

## 半平面内的向量

记 $q=1/(4t)$。对 $\Re z\ge b$ 考察
$$
                  V(z)=e^{(z-b)q L} I[e^{-t m^2/z}] .
$$
普通范数在整个闭半平面至多按 $1+|z|$ 的固定幂增长，内部全纯，边界强连续。关键是不能只在每个有限圆内使用高斯的严格指数余量。下面给出无穷远上盖。

将 $e^{-t m^2/z}$ 写成
$$
        \sqrt{\frac z{\pi t}}\int_0^\infty
                            e^{-z q l^2}\cos(ml)\,dl .
$$
在 $l=R$ 分段，前段的磁波长度支撑至多 $R$。确实偶延拓后卷积光滑近似单位，仅把支撑加宽趋零，质量一侧乘以趋一的有界窗。原截段属于 $L^2(d\rho_X)$，由下述一次分部估计也可见。尾段在 $m\le1$ 时用绝对值积分，在 $m>1$ 时先对 $\cos(ml)$ 取一次原函数，得
$$
     \left|\sqrt{\frac z{\pi t}}\int_R^\infty
                   e^{-z q l^2}\cos(ml)\,dl\right|
        \le C_{b,t} (1+|z|)^{3/2}(1+m)^{-1}
                         e^{-(\Re z) q R^2} .
$$
于是磁波在 $\Lambda>R$ 的普通范数有同样上盖，去掉 $1/(1+m)$，用 $\int (1+m)^{-2}d\rho_X<\infty$。对 $R=0$ 直接取全波。按长度平方分层，得到
$$
       \|V(z)\|^2\le C_{b,t} (1+|z|)^3
            \left[1+2(\Re z-b)q\int_0^\infty
                                  e^{-2bq r}dr\right] .
$$
相同的分层使有界长度截断在 $z$ 的每个紧集一致收敛，故所列全纯性和边界连续性成立。

将单位圆盘用 $z=b+s(1+w)/(1-w)$ 映到半平面内。对 $V(1)$ 的单位方向与 $V(z)$ 的标量配对作对数次平均。内圆上的正对数有 $C_{b,t}(1+|\log|1-e^{i\theta}||)$ 的可积上盖，负对数用 Fatou，得到
$$
       \log\|V(1)\|^2
              \le\mathbb E\log\|V(b+isY)\|^2
              =\mathbb E\log n_X(2bt/(b^2+s^2Y^2)).
$$
边界范数对数可积由磁滑动幂。$\log|z|$ 在此半平面调和，负部有界，增长也只有对数。对同一圆盘作平均得 $\mathbb E Z=0$。这证明 (1)。

## 单处取等

若 (1) 取等，在 Jensen 前使用的标量投影也须在几乎处处的边界点保范。因边界连续，$V$ 在整条有限边界上共线。任一与 $V(1)$ 正交的线性泛函给边值恒零的全纯函数，由局部零延拓即知恒零。因此在 $r\ge1$ 的实轴上有
$$
           u_{t/r}=\alpha(r)e^{-(r-1)q L}u_t,\qquad
              \alpha(r)=n_X(t/r)/n_X(t).
                                                                    \tag{3}
$$
为求常数，用前稿的 $I[\chi(\epsilon m)]$ 在两端配对，$\chi$ 实偶 Schwartz，余弦原像支在 $[-1,1]$，$\chi(0)=1$。指数在该槽长度支撑内与一相差 $O_r(\epsilon^2)$，而范数至多 $C\epsilon^{1/2-\beta}$。撤该窗即得 (3)。

对 $r=t/x,t/y$ 两次使用 (3)，可知
$$
            \frac{n_X(x+y)}{n_X(x)n_X(y)}
                    \ \text{只依赖于 }1/x+1/y\qquad(0<x,y<t).
$$
令 $p(x)=x^2(\log n_X)'(x)$。沿分母倒数的和固定的曲线微分，
$$
                \frac{p(x)-p(y)}{x-y}
                       =\frac{p(x+y)}{x+y}.
$$
固定 $x+y$，左边的中心差商与步长无关，故 $p'''=0$。代回知常数项为零。由实解析性 $n_X(x)=C x^{-\delta}e^{a x}$ 于全部正轴，磁谱的共同上下幂迫使 $a=0$，$\delta\in[\alpha-1/2,\beta-1/2]$。因此 $\Delta=1/2+\delta$ 给 $K_X(r)=r^{-2\Delta}$，此时未预设整场伸缩。

在 (3) 取 $r=2$。将两端乘 $e^{qL}$ 得
$$
            G_{1/2,X}(t/2)= 2^{2\delta}n_X(2t)=n_X(t/2).
$$
故 (2) 在对应参数及真二点指数的两步都取等。由[相反指数 (2)](opposite.md)后即得整场固定。反向在固定点可用 t16w [固定点长度交织](../../20261211-conformal-locality/light/fixed.md)和参考 Gaussian 公式。参考长度波为常数乘 $t^{-\delta}e^{-L/(4t)}$，故 $G_{s,X}(t)=b^{-\delta}n_X(2t)=n_X(2bt)$。由 $\mathbb E Z=0$ 得 (1) 取等。


## 无穷热时条件可换成一枚有限参数的下界

再采用 02 [端点回归 (1)、(6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)、03 [单热判据的回归段](../../20261211-ising-c4-03-even-channel/balance/criterion.md#回归只测二点量)和 07 [全场选择](../sphere/conjugacy.md)。固定任意 $t>0,\ 0<s<1$，定义
$$
      d_{s,t}(X)=\mathbb E\log n_X(2bt e^Z)-\log n_X(2bt).
$$
则
$$
 \boxed{\quad
     \text{完整 C}\quad\Longleftrightarrow\quad
     \text{每枚 }d_{s,t}(X)\le0\text{ 的实际切线均有 }
                  G_{s,X}(t)\ge n_X(2bt).
       \quad}                                                       \tag{4}
$$
这里下界只需测 $r=t$，无需 03 无穷截口稿中所有充分大的热时间。比较端也随 $s$ 改变。特别 $s=1/2$ 时是
$$
        \big\|e^{\Lambda^2/(8t)}I[e^{-t m^2}]\big\|^2
                                      \ \ge\ \int e^{-tm^2}d\rho_X(m) .
$$
还可在这些切线上以历史有界列上的 $D(1/(4t))\le 1/(4 n_X(t))$ 作充分条件，使用[前稿 (1)](opposite.md)。这个检验只用一个水平壳上的数值及磁谱，同一壳上有跳时可用右值。

证明。令
$$
       J(X)=\tfrac12\mathbb E\int_0^Z
                [\log n_X(2bt e^v)-\log n_X(2bt)]\,dv .
$$
沿 $\sigma_r X=X_{[e^r]}$，对数时间变换为平移 $2r$ 加一份与 $v$ 无关的常数。对数导数由磁谱幂上盖和定倍比较一致有界。因 $Z$ 有二阶矩、均值为零，$J$ 连续有界，沿流导数恰为 $d_{s,t}$，亦连续有界。若 C 失败，非固定集上必须有一点令 $d_{s,t}\le0$。否则导数处处严格正，以 02 回归测度对 $J(\sigma_1X)-J(X)$ 作单边积分，负部为零，按其端点式积分应为零，与非固定集上测度非零矛盾。在该点由 (1) 的严格性违反 (4) 所求下盖。反向是固定点的计算。

若取 $s\downarrow0$，$G_{s,X}(t)-n_X(2bt)$ 的一阶系数为
$$
        \frac1{2t}\left[\|\Lambda u_t\|^2
                              -4t^2\|M u_t\|^2\right].
$$
这正接 t16w [单条线段 (1)](../../20261211-conformal-locality/light/single.md)的对角式。这里只在单个固定 $s$ 作 (4) 的判据，不以一阶项的符号替代有限参数的不等式。
