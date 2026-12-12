# 长度截断的乘子及热窗极限

采用[两预解压力 (1)](pair.md)、[交叉能量 (5)](energy.md#长度窗的一次矩)及所引候选输入。写 $\delta=\Delta-1/2\in(0,1/4)$，$b=3/2+\delta$，$\tau=7/2-\delta$，$C=4B h_Q(1)$。快速短距端的条件仍为 $w(u)=O_X(u^a),\ a>1$。对 $f_u(m)=e^{-u m^2}$，$\Re u>0$，写
$$
 \begin{aligned}
   \varphi_u(s)&=\frac{s^{\delta-1}}{(4u)^\delta\Gamma(\delta)}
                         e^{-s/(4u)},\qquad
   G_{u,T}(m)=\int_T^\infty\varphi_u(s)j_\delta(m\sqrt s)\,ds,\\
   W_P(u,T)&=\sqrt P\,\mathbf1_{\kappa_P\le T}J_P G_{u,T},
   \qquad
   D_P^+(u,v)=\int_0^\infty
                         \langle W_P(\bar u,T),W_P(v,T)\rangle\,dT .
 \end{aligned}
$$
$J_P,\kappa_P$ 如交叉能量稿，内积第二槽线性。

## 结论

在 $\Re u,\Re v>0$ 上局部全纯收敛，
$$
 \boxed{\qquad D_P^+(u,v)\ \longrightarrow\
      \frac{C}{\mathrm B(5/2,5/2)\Gamma(\tau)}
                     \frac{(uv)^{3/2}}{(u+v)^b}.\qquad}             \tag{1}
$$
幂按两个因子分别从正实轴延拓。且任给 $\epsilon>0$，在 $|\arg u|,|\arg v|\le\pi/2-\epsilon$ 上
$$
             |D_P^+(u,v)|
                   \le C_{X,\epsilon} |uv|^{3/4-\delta/2}
                                     \qquad(P>0).                   \tag{2}
$$
这里 $D_P^+$ 包含真实磁谱相对齐次参考谱的修正。证明用预解波的长度尾控制热窗，规避了仅由实 Laplace 数据作不稳定反演。

## 同一长度上的乘子

以下 (3)–(4) 正是 03 [Bessel 尾传播 (6)](../../../20261211-ising-c4-03-even-channel/support/bessel.md#从一个实预解传到每个高斯)换单位后的形式。保留简证以便[全角严格性](point.md#严格正定)使用局部乘子。

令
$$
     \varphi_*(s)=\int_0^\infty e^{-v}\varphi_v(s)\,dv,\qquad
        W_P^*(T)=W_{P,R_1}(T),
$$
后者是[交叉能量稿 (5)](energy.md#长度窗的一次矩)的预解窗。对 $h=\varphi_u/\varphi_*$，
$$
 \boxed{\quad
   W_P(u,T)=h(T)W_P^*(T)
         +\int_T^\infty h'(s)\mathbf1_{\kappa_P\le T}W_P^*(s)\,ds .
        \quad}                                                      \tag{3}
$$
事实上将 $\varphi_u=h\varphi_*$ 代入 $G$，对参考尾积分分部。在 $s\ge T$ 时有 $\mathbf1_{\kappa_P\le T}\mathbf1_{\kappa_P\le s}=\mathbf1_{\kappa_P\le T}$，投影后得到 (3)。在每个固定 $T>0$ 上，尾积分的分部先对普通质量 $m$ 进行，再由[参考修正稿的尾界](correction.md#核在质量右半平面的延拓)在 $L^2(\rho_P)$ 取。无须 $j_\delta(m\sqrt s)$ 本身在该空间。由标量核 $\mathbf1_{T\le s}|h'(s)|$ 的 Hilbert–Schmidt 范数，
$$
   \|W_P(u,\cdot)\|_{L^2(dT)}
      \le\left(\|h\|_\infty+
                 \left[\int_0^\infty s|h'(s)|^2 ds\right]^{1/2}\right)
                                                   \|W_P^*\|_{L^2(dT)}.
                                                                    \tag{4}
$$
(3)–(4) 同样适用于任意相对剖面 $h$，只须上述分部有意义和右端有限。

对内紧 $u$，(4) 的括号一致有界，且对任意固定阶 $u$ 导数仍然成立。确实，消去 $s^{\delta-1}$ 后，分母是常数乘
$$
              d(s)=\int_0^\infty v^{-\delta}e^{-v-s/(4v)}dv .
$$
在 $s\le1$，$d\asymp1,\ |d'(s)|\le C s^{-\delta}$，后式换元 $v=s/t$。在 $s\ge1$，限制 $\sqrt s\le v\le2\sqrt s$ 得 $d(s)\ge c e^{-C\sqrt s}$，$d'$ 有界。分子及固定阶导数在大端均有 $O(e^{-c s})$ 上盖，故 (4) 可用，且给出强全纯性。

## 两端的共同界

$P\ge1$ 时 $\|W_P^*\|$ 由交叉能量稿 (5) 第一行及有限段上的[参考修正 (1)](correction.md)有界。$P<1$ 用真实质量增长
$$
       \rho_P([0,L])\le C_X P^{-2\delta}
                    \big[(PL)^{2\delta_-}+(PL)^{2\delta_+}\big],
            \qquad 0<\delta_-\le\delta_+<1/4 .
$$
去掉投影，按参考修正稿中对实质量的双尾上盖，
$\int|G_{R_1,T}(m)|^2dT\le C(1+m)^{-1-2\delta}$，所以
$\|W_P^*\|^2\le C_X P^{1-2\delta+2\delta_-}$。这证明全部 $P>0$ 上局部一致的热窗界。

再对 $l>0$ 作精确换元，$\varphi_{lu}(ls)l=\varphi_u(s)$，从而
$$
          \|W_P(lu,\cdot)\|^2_{L^2(dT)}
                    =l^{3/2-\delta}\|W_{P/\sqrt l}(u,\cdot)\|^2_{L^2(dT)} .
$$
取 $l$ 为热参数的模，使用单位圆弧上的界并在两槽用 Cauchy 就得 (2)。

## 由实预解窗识别全部极限

由 (2) 有全纯紧性，并可在两槽以 $e^{-zu-yv}$ 对正实热参数积分后通过极限，$z,y>0$。极限前的结果正是两个预解窗内积，逐个 $P$ 由热窗定义作 Laplace 变换，或直接用[参考修正 (1)](correction.md)。极限因此为[两预解压力 (1)](pair.md)的右端，其最后一节给出的双 Laplace 表示恰是 (1)。由两次 Laplace 唯一性及解析延拓，所有极限均相同。

这里没有从 $D_P^+$ 中直接删去任意单个热参数上的参考修正。下页[逐点线段](point.md)在共同尺度积分后计算这项。
