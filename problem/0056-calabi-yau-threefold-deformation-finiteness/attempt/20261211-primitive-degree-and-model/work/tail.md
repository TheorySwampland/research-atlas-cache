# 秩二端上的相对 Chern 跳变

本节将[小收缩的计数](mass.md)放进[秩二无限端的坐标](movable-wall.md)。结论限于指定的端，尤其需要下文的横向体积导数为正，未断言所有无限端都如此。新推导待独立复核。

## 假设与结论

设 $X_0$ 是 Picard 数二的题定三维簇，在共同整格标记下有无限序列的相邻 ample 室，所过的墙均为小收缩，$w_i$ 为第 $i$ 墙的原始正整生成元，$X_i$ 是 $(w_i,w_{i+1})$ 的模型。记 $H$ 为初始 ample 整类，$\alpha$ 为前向极限射线的代表，取 $\det(H,\alpha)=1$，
$$
 w_i=h_i\alpha+g_iH,\quad u_i=g_i/h_i\downarrow0,\quad
 l_i=\sqrt{h_i g_i},\quad S_i=\sqrt{h_i/g_i}.
$$
记 $F_i,c_i$ 为 $X_i$ 的三次交形式和第二 Chern 线性形式，$F_i$ 亦表示极化后的三线性型。置
$$
 v_i=F_i(w_i),\quad t_i=c_i(w_i),\quad
 p_i=c_i(H),\quad q_i=c_i(\alpha).
$$

附加以下三个条件，允许丢掉任意有限前段。

1. $h_i g_i$ 有上界。即墙斜率满足一个单侧二次逼近上界，不要求有统一下界。
2. $C_\infty=\lim_i F_i(H,\alpha,\alpha)>0$。
3. 第 $i$ 面墙的跳变，记 $\beta(E)=\det(E,w_i)$，满足
$$
 F_i-F_{i-1}=-a_{i-1}\beta^3,\qquad
 c_i-c_{i-1}=2b_{i-1}\beta,\qquad b_{i-1}^3\le C a_{i-1}N_i^2 ,     \tag{1}
$$
    其中 $C$ 一致，$N_i$ 是该墙在 $X_i$ 上[可计的分支数](mass.md#一阶结构的计重)。可以选约化不可约分支数，但需要核查 (1) 的最后一个不等式。普通互不相交的 $(-1,-1)$ 曲线的 flop 满足此项，因为若曲线泛函为 $-m_j\beta$，这里曲线取在 $X_i$ 上，则 $a_{i-1}=\sum m_j^3,\ b_{i-1}=\sum m_j$，再用 Hölder 即可。此例允许 $m_j$ 和分支数无界。一般虚重数不能直接算作 $N_i$。

在这些条件下，
$$
 \sum_i \left(\frac{2b_{i-1} h_i g_i}{t_i}\right)^3<\infty,\qquad
 \frac{p_i g_i}{t_i}\longrightarrow0,\quad
 q_i\ge\exp(-o(i^{2/3})),                                    \tag{2}
$$
其中最后一个式子表示 $\max(0,-\log q_i)=o(i^{2/3})$。因而
$$
 t_i=h_i^{1-o(1)}\quad\text{按对数增长率理解},\qquad
 v_i=O_\epsilon(t_i^{1+\epsilon})\quad(\epsilon>0).           \tag{3}
$$
若还有 $b_{i-1}=O(N_i)$，则 $q_i\gtrsim (1+i)^{-2}$ 且 $v_i=O((1+i)^2t_i)$。

## 交形式的尺度与最小除子

前文 (W3)–(W4) 给出 $h_i\to\infty,\ g_i\to0$ 和
$$
 \sum_{j\ge1}a_{j-1} h_j g_j^2<\infty .
$$
在坐标 $x=h/S_i,\ y=S_i g$ 下，即 $E=h\alpha+gH$，有
$$
 S_i^{-1} F_i(x,y)\longrightarrow 3 C_\infty x^2y.            \tag{4}
$$
为逐项检查，$x^3$ 系数是 $-u_i^{-1}\sum_{j>i}a_{j-1}g_j^3$，绝对值不超过上述收敛级数的尾和。$xy^2$ 系数除以三的增量部分是 $\sum_{j\le i}a_{j-1}h_jg_j^2(u_i/u_j)$，$y^3$ 系数的增量部分为相同的和取负并改成 $(u_i/u_j)^2$。二者均由支配收敛趋零。起始项各带 $u_i$ 或 $u_i^2$。这就证明 (4)。

墙向量坐标为 $(l_i,l_i)$，所以
$$
 v_i\sim3 C_\infty S_i l_i^3
       =3 C_\infty h_i^2 g_i .
$$
最小素除子次数 $L_i=\min_P F_i(w_i,w_i,P)$ 满足 $L_i\gtrsim v_i$。确实，所有有效除子的坐标都满足 $y\ge0$、$x+\kappa y/S_i^2\ge0$，由[前向和初始测试](movable-wall.md#取最短测试锥格点)得到；$\kappa=F_0(H)/F_0(H,H,\alpha)$ 固定。由 (4) 在这个锥的单位截面有
$$
 F_i(w_i,w_i,P)\ \gtrsim\ S_i l_i^2\|P\| .
$$
$P$ 若与 $w_i$ 共线，由原始性得 $\|P\|\ge \sqrt2 l_i$。否则因变换保行列式绝对值，$\|P\|\ge1/(\sqrt2 l_i)$。由条件 1，两种下界都至少为固定正数乘 $l_i$，证毕。

另有 $t_i=O(v_i)$。取统一的 $m$ 使 $m w_i$ 自由。其截面数是 $m^3 v_i/6+mt_i/12$，又由像非退化和次数界至多为 $m^3v_i+3$。故[计数 (2)](mass.md)给
$$
 N_i^2 v_i=O(t_i^3).
$$
由此和 (1)，
$$
 \left(\frac{2b_{i-1}h_i g_i}{t_i}\right)^3
 \lesssim \frac{a_{i-1}(h_i g_i)^3}{v_i}
 \lesssim a_{i-1} h_i g_i^2 .                               \tag{5}
$$
这给出了所需的可求和性。

## 相对跳变的递推

置 $x_i=p_i g_i/t_i\in(0,1)$ 和 $R_i=2b_{i-1}h_i g_i/t_i$。由于 $c_{i-1}(w_i)=c_i(w_i)$，有
$$
 x_i-R_i=\frac{p_{i-1}g_i}{t_i}
 =\frac{x_{i-1}}{x_{i-1}+(u_{i-1}/u_i)(1-x_{i-1})}.           \tag{6}
$$
相邻的 $u_{i-1}/u_i$ 统一大于一且远离一，因为
$$
 1\le \det(w_{i-1},w_i)
 =l_{i-1}l_i\left(S_i/S_{i-1}-S_{i-1}/S_i\right)
$$
且 $l_i$ 有上界。这也说明 $\log h_i$ 至少线性增长，因 $h_i\ge 1/g_{i-1}=S_{i-1}/l_{i-1}$。

由 (5) 有 $R_i\to0$。式 (6) 意味着 $x_i$ 只可能趋于零或一。具体地，用某个固定 $\rho>1$ 替代 (6) 中的尺度比，右侧得一递增上界函数 $f$，在开区间上 $f(z)<z$。若 $\liminf x_i<1$，取其上方的 $a<1$。充分远后，一旦 $x_i\le a$，以后一直如此，因为 $R_{i+1}<a-f(a)$。再用 $\limsup x_i\le f(\limsup x_i)$ 即知 $x_i\to0$。另一种情况 $x_i\to1$ 会给 $p_{i-1}/p_i=1-R_i/x_i\to1$，与 $p_i\ge2h_i$ 的至少指数增长矛盾。

于是
$$
 \frac{q_{i-1}-q_i}{q_{i-1}}=\frac{R_i}{1-x_i+R_i}=O(R_i).
$$
所以 $\log(q_{i-1}/q_i)$ 的立方可求和。对尾部用 Hölder，再让所取尾部的三次和趋于零，得 $\log(q_0/q_i)=o(i^{2/3})$。结合 $t_i=q_i h_i/(1-x_i)$、$\log h_i\gtrsim i$ 及 $v_i=O(h_i)$ 即得 (3)。

在附加的 $b_{i-1}=O(N_i)$ 情形，计数直接给
$$
 R_i\lesssim h_i g_i\sqrt{t_i/v_i}\lesssim\sqrt{h_i g_i q_i}
      \lesssim\sqrt{q_i}.
$$
故 $q_i^{-1/2}-q_{i-1}^{-1/2}=O(1)$，所述改进成立。

## 结论的边界

(3) 不排除 $v_i,t_i$ 同时指数增长，尤其没有推出未标记模型有限性。它排除了指定端上所有固定幂次 $t_i=O(v_i^{1-\epsilon})$ 的增长方案。若 $C_\infty=0$，或墙不是所述二次逼近，或虚重数尚无可计的几何实现，则仍只保留[一般逐墙界](movable-wall.md)。
