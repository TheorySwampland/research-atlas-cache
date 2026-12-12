# 首态平均的幂误差及无穷远振幅

Lacia，ising-07。取[全部缩小半径 (1)–(7)](record.md)及其候选前提，另用[双向鞅 (1)](rotation.md)、[竖带交集 (1)](separation.md)。将长度 $r$ 的单位首态记为 $v_r^x$。与该稿相同，平均后除以 $Z_X(r)$ 得到 $V_{X,r}(f)$。无首态射线传递或尺度律前提。

## 结论

有确定 $\zeta>0$，对任一固定的实光滑紧支窗 $f$，有
$$
 \boxed{\qquad
       \|V_{X,r}(f)-\xi_X(f)\|\le C_f r^\zeta
                \qquad (0<r\le1).
            \qquad}                                                 \tag{1}
$$
常数对实际切线 $X$ 一致。按[纪录稿 (5)](record.md)的 $m_Y(s)=\|v_1(\psi_s)\|/\|\xi_Y(\psi_s)\|$，有函数 $\ell(Y)$ 满足
$$
 \boxed{\begin{aligned}
      &c\le\ell(Y)\le C,\qquad m_Y(s)=\ell(Y)+O(s^{-\zeta})\quad(s\ge1),\\
      &Z_X(r)g_X(r)=\ell(X_{[r]})+O(r^\zeta).
 \end{aligned}}                                                     \tag{2}
$$
$\ell$ 对归一切线连续，与参考窗选择无关。特别可在 (1) 中将 $V_{X,r}(f)$ 换成 $g_X(r)v_r(f)/\ell(X_{[r]})$。正高度下有
$$
       \left\|\frac{g_X(r)}{\ell(X_{[r]})}P_t v_r^0-u_{X,t}^0\right\|
                   \le C g_X(t)(r/t)^\zeta \qquad (0<r\le t),       \tag{3}
$$
必要时缩小 $\zeta$。左侧的共同正倍数不再依赖所选终点 $t$。

## 近似面片支撑

暂略 $X$。取[小片上盖 (3)](record.md)的 $0<\delta<\eta$，令 $\gamma=\beta+\delta<1$。所有 $r\le1$ 和二幂 $r\le a\le1$ 均有该上盖，有界尺度段由[纪录稿 (5)–(6)](record.md)吸收。于是[时间连续性 (3)](time.md)可用。

固定 $f$ 支在半宽 $L$ 方片，$\chi$ 为 $[-1,1]$ 中的非负光滑概率窗，$h(x,t)=f(x)b^{-1}\chi(t/b)$，其中 $r\le b\le1$。由时间连续性及 $d_t(f,f)$ 随 $t$ 单调，
$$
    \|\Phi_r(h)-V_r(f)\|\le C_f b^{1-\gamma} .
$$
此处取**欧氏整场**二次范数，面读数在两时刻之差的平方均值是 $2d_{|t|}(f,f)$，无需把它与投影误差等同。把体读数的积分平面改为法向沿第 $i$ 坐标的面，即取一个旋转 $R$ 使 $Re_3=e_i$，用 $\mathcal U(R)\Phi_r(h\circ R)$。它只读 $S_i=\{|x_i|<L\}$ 的体场，因为所有涉及的平面均在这张竖带内，不要求每个单面的读数在面内局部。由[整场旋转 (1)](rotation.md)与 $\|h\|_2\le C_f b^{-1/2}$，其与 $\Phi_r(h)$ 的二次差至多 $C_f\sqrt{r/b}$。故[竖带交集 (1)](separation.md)给
$$
    \|(1-\Pi_Q)V_r(f)\|
              \le C_f\big(b^{1-\gamma}+\sqrt{r/b}\big)
              \le C'_f r^\kappa,\qquad
        \kappa=\frac{1-\gamma}{3-2\gamma}>0,                        \tag{4}
$$
其中 $Q=[-2L,2L]^2$，取 $b=r^{1/(3-2\gamma)}$。此式给出真面读数的定量局部替身。

## 小片压缩

以 $\psi$ 为固定参考窗。取二幂 $r\le a\le1$，以 $a$ 作为长度单位，用 (4) 于 $V_{X_{[a]},r/a}(\psi)$，再按二次范数换回 $V_{X,r}(\psi_a)$。后者的范数至多 $C a^{-\delta}g_X(a)$，前者与一一致可比。因此
$$
  F_a=\Pi_{aQ} V_{X,r}(\psi_a),\qquad
  \|V_{X,r}(\psi_a)-F_a\|
               \le C a^{-\delta}g_X(a)(r/a)^\kappa .
$$
$F_a$ 翻号奇。对它使用[局部余项 (4)](record.md)，得某个与 $f$ 无关的 $b_a$ 满足 $|b_a|\le C a^{-\delta}$，并有
$$
  \|V_{X,r}(f*\psi_a)-b_a\xi_X(f*\psi_a)\|
          \le C_f\big[a^{\eta-\delta}+a^{-\beta-\delta}(r/a)^\kappa\big].
                                                                    \tag{5}
$$
这里取 $\eta$ 已缩小到 $\beta+\eta<1$，内圈项已并入第一项。两边的 $f*\psi_a$ 换为 $f$ 至多再付 $C_f a^{1-\delta}$，由[固定支撑上盖 (2)](boundary.md)、磁二点可积及一阶导数。取 $a$ 与 $r^{\kappa/(\eta+\beta+\kappa)}$ 同阶，即可取
$$
           \zeta_0=\frac{\kappa(\eta-\delta)}{\eta+\beta+\kappa}>0 .
$$
在 (5) 先取 $f=\psi$，由两向量范数相等且有正下盖、配对非负，得 $b_a=1+O(r^{\zeta_0})$。再用于一般 $f$ 得 (1)。在固定支撑中常数只需 $f$ 的上确界与一阶导数界，因 (4) 只用于 $\psi$，(5) 的积分上盖只付固定支撑和上确界。

## 跨倍率

对 $1\le c_0\le2$ 的全部 $\psi_{c_0}$，(1) 与[纪录稿 (6)](record.md)给
$$
                 m_Y(c_0s)/m_Y(s)=1+O(s^{-\zeta_0}) .
$$
在充分大 $s$ 取对数，二幂求和、最后再补一段 $c_0$，得 $\log m_Y(s)$ 在无穷远有一致极限，尾部 $O(s^{-\zeta_0})$。由共同的有限段上盖和正下盖证 (2)。每个固定 $s$ 的 $m_Y(s)$ 连续，由[正取向首态强连续 (2)](../ground/strong.md)、固定窗的平移传递和支配收敛；故 $\ell$ 连续。若将 $\psi$ 换为另一枚非负光滑紧支概率窗，按 (1) 对新窗使用原定标即可得两份 $m_Y$ 的比趋一，所以 $\ell$ 相同。

最后在长度单位一证 (3)。任取 $a\in(0,1)$，将 (1) 用于 $\psi_a$，常数至多 $C a^{-3}$，因一阶导数上盖。将预测平均改为点时，$P_1 v_r^x/Z_X(r)$ 的水平一阶导数由[能量带上盖 (4)](boundary.md)一致有界，原磁点同理。故点误差至多 $C(a+a^{-3}r^{\zeta_0})$。取 $a=r^{\zeta_0/4}$，由 (2) 解除 $Z_X(r)$，再按 $t$ 换元，利用 $g_{X_{[t]}}(r/t)=g_X(r)/g_X(t)$。这给 (1)–(3) 共用的 $\zeta=\zeta_0/4$。在 (3) 同时作固定次数时间与空间导数也可，每阶在右侧另乘 $t^{-1}$，只需留出半份正时间。
