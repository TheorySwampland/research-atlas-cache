# 用许多远隔弱窗固定方差，比较单窗三阶响应

ising-04，Lacia。采用[二次读数](double.md)的单层原题与候选输入。以下对任意两份实际切线 $X,Y$ 假设
$$
            W_X(f)\le W_Y(f)
       \qquad(0\ne f\in C_c^\infty(\mathbb R^3),\ f\ge0).            \tag{1}
$$
只比较两次正剂量，不对有号扰动或原始场单位作序假设。仍有 $m=e^{-v},\ Z=X/m,\ z=mH$，其中 $F'_X(H)=m$。写
$$
 \begin{aligned}
     J_X(f,v)&=4 B_X(f,v)-B_X(2f,v),\\
     S_X(f,v)&=-\kappa_{3,\mu_{Z,z}}(Z(f)),\\
     c_X(H)&=F_X''(H)/F_X'(H)^2,\qquad
                k_X(H)=-F_X'''(H)/F_X'(H)^3 .
 \end{aligned}
$$
$J_X(tf,v)=(2/3)t^3 S_X(f,v)+O(t^4)$，$c_X$ 是均值一的场的磁化率。$c_X$ 从无穷严格降至零，导数处处负。记 $H_X[c]$ 为反函数，
$$
         M_X(c)=F'_X(H_X[c]),\qquad K_X^*(c)=k_X(H_X[c]).
$$
这里 $K_X^*$ 专指标量三阶量，零场二点仍写 $K_X(x)$。每份场可独立改单位，$c,K^*$ 及均值一的读数不变。

## 任意方差配平下的三阶序

可取同一组固定非负紧支窗 $g_i$，不全为零，权 $a_i\ge0$。设
$$
                      U_X(v)=\sum_i a_i V_X(g_i,v)
$$
且至少一个非零窗的权为正。$U_X$ 连续且导数严格正，由 GHS 和单位随 $v$ 增长，值域为 $(0,\infty)$。可另加非负倍数的 $c_X(H)$ 作为一项，或只用该项。确实 $\mathbf1_{[0,L]^3}/L^{3/2}$ 的方差收敛到 $c_X(H)$，由恒源截断核可积。指标可用光滑函数逼近。$Y$ 侧取完全相同的窗和权。

若取到 $U_X(v_X)=U_Y(v_Y)>0$，则
$$
                \boxed{\quad
                   S_X(f,v_X)\ge S_Y(f,v_Y)
                              \qquad(f\ge0).
                        \quad}                                     \tag{2}
$$
给出含非线性项的版本。把一份任意非负窗 $p$ 放在旁边，解
$$
     \tfrac12 b U_X(w_X)+B_X(p,w_X)=1,\qquad
     \tfrac12 b U_Y(w_Y)+B_Y(p,w_Y)=1,\qquad b>0.
$$
那么
$$
                  J_X(p,w_X)\ge J_Y(p,w_Y).                         \tag{3}
$$
确实对每个 $i$ 另放 $N$ 份 $\sqrt{b a_i/N}\,g_i$，先按[分离极限](double.md#读数和可分开的窗)逐个 $N$ 得到有限和版本的 (1)，再令 $N\to\infty$。这些窗的 $B$ 之和趋 $b U/2$，翻倍后趋 $2bU$，对 $J$ 无贡献。参数由单调夹逼传递。常量方差项最后送 $L$。以 $p=tf,\ b=2/U_X(v_X)$ 代入 (3)，$t\downarrow0$ 便得 (2)。

## 周期试验的传递

以下用[周期体积](cell.md#周期体积)的单层压强。记
$$
      \mathcal P_X(h;t a)=\lim_{L\to\infty} L^{-3}
             \log E\exp X((h+t a)\mathbf1_{[0,L]^3}),
$$
$h>0$，$a$ 光滑实周期，允许同一周期的多枚扰动。它在 $t=0$ 附近和 $h$ 联合实解析，且
$$
       \partial_t^n\mathcal P_X(h;0\,a)
       =\lim_{L\to\infty} L^{-3}
            \kappa_{n,\mu_{X,h}}(X(a\mathbf1_{[0,L]^3})).
                                                                    \tag{4}
$$
左侧的方向是 $a$。确实在全域恒源上局部加入 $t a$，与只在盒内加恒源后的改变量相比，按[任意边界影响](bias.md#恒源局部律)两者每体积相差趋零。只需先留一层固定厚度的边界，内点用这层宽度作隔离半径。外场先截在更大盒。对固定 $h$，$|t|\|a\|_\infty<h/2$ 的复盘上由 Lee–Yang，局部加场对数比有零点值为零的全纯分支。实部上盖按实增量均值的上盖为 $C_hL^3$，与外盒无关。按[恒场正规族论证](../band/periodic.md#增长域中的截断二点)，先送外盒再送 $L$，得导数传递。局部常源加权与 $\mu_{X,h}$ 的定义一致。此处和后文只需边长为周期整数倍的立方率先取极限。

取 (2) 的 $f$ 为大盒的指标，除体积，按 (4) 得
$$
                     k_X(H_X)\ge k_Y(H_Y)
            \quad\text{只要前述某种 }U\text{ 已配平}.              \tag{5}
$$
特别取 $U=c$，则 $K_X^*(c)\ge K_Y^*(c)$ 对一切 $c>0$。求导给
$$
 \boxed{\qquad
      \frac{d\log M_X}{d\log c}
                          =-\frac{c^2}{2c^2+K_X^*(c)},\qquad
                  r(c)=\frac{M_X(c)}{M_Y(c)}
                          \ \text{非减}.
        \qquad}                                                     \tag{6}
$$
确实 $dc_X/dH=-F'_X(H)(2c_X^2+k_X)$。这个序只用对数矩母函数校准后的翻倍读数。没有假设单个三阶响应随实源单调。
