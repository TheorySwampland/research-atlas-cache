# 连续磁平方读数的短距界

本页和[体温度形变](volume.md)使用同一组前提。简写 $\mathbb P_X^0$ 为原极限律。固定 $\phi$ 非负、紧支、光滑、积分一、支在单位盒内。定义
$$
 V_h(z)=\frac{X(\phi_{h,z})^2-\mathbb E_X^0 X(\phi_{h,z})^2}
               {\Lambda_X(X(\phi_{h,z})^2)},\qquad
 S_h(f)=\int f(z)V_h(z)\,dz .
 \tag{1}
$$
这是对任意场样本可算的函数，分子与分母的定标始终用**临界**律。$f$ 可为有界紧支可测测试。令
$$
  A(s)=K_X(se_1)^{1/2},\qquad
  B(h)=1+\int_{h<|x|_\infty<1}K_X(x)\,dx,\qquad 0<h\le1.
$$
由[输入 (2)、(5)](input.md)，$A$ 与 $\sqrt {K_X}$ 于同壳可比，固定倍径可比，$A(s)/A(t)\le C(t/s)^d$、$A(s)\ge c A(t)$ 于 $0<s\le t\le1$，并有
$$
     B(h)\asymp1+\sum_{h\le s\le1,\ s\ {\rm dyadic}} s^3 A(s)^2,
               \qquad h^3 A(h)^2\lesssim B(h)\lesssim A(h).
 \tag{2}
$$
末项用 $\int_{|x|\le1} A(|x|)\,dx<\infty$。固定较大距离范围内 $A$ 可在上界中把参数截在一。

## 双端

以 $V_0$ 表示分离插入的热标签，涉及它的记号只指 $J_X$。特别地，
$$
  D_h(x)=J_X(0; V_h(x)),\qquad D_0(x)=K_X(x)\quad(x\ne0).
$$
$J_X(0;V_h(x))$ 是对二次多项式取线性组合，允许其磁窗碰到原点。对 $r=|x-y|_\infty$ 在固定有界范围、$s=\max(h,k,r)>0$，有
$$
 \begin{aligned}
   0&\le \mathbb E_X^0[V_h(x)V_k(y)]\le C A(s)^2,\\
   \left|\mathbb E_X^0[V_h(x)V_k(y)]-K_X(x-y)\right|
        &\le C A(r)^2\big((h/r)^\gamma+(k/r)^\gamma\big)
                              &&(r\ge C_0\max(h,k)).
 \end{aligned}
 \tag{3}
$$
包括一端为零尺度的上述记号。可缩小 $\gamma>0$。故 $D_h$ 为正的近似核，若 $B(h)\to\infty$，则
$$
    L_h:=\int_{|x|_\infty\le1}D_h(x)\,dx\asymp B(h),\qquad
    \frac1{L_h}\iint f(x)b(y)D_h(x-y)\,dx\,dy
                \longrightarrow \int f b .
 \tag{4}
$$
$L_h\asymp B(h)$ 对充分小 $h$ 成立。下界只需取 $r\ge C_1 h$，$C_1$ 充分大，利用固定倍比较把前若干壳的费用移至后面。每个固定去心紧集上 $D_h$ 一致有界，故归一化后质量集中于零。平移在 $L^1$ 连续即给 (4)，$f,b$ 有界紧支，可变号。

## 格上证明与一个条件版本

在原格写 $P(s)=p_{sR}/p_R$，$M(s)=g_{sR}/g_R$，$1/R\le s\le1$，下端不足一格时截断。暂取 $hR$ 充分大，$V_{R,h}$ 用[上游格平方 (2)–(3)](../20261211-tangent-uniqueness/thermal/insertion.md)的公式，$V_{R,0}=Y_{R,e}$，点位置取起点。格上用 $P$ 代 $A$。任意固定 $j\ge1$，
$$
 \begin{aligned}
     \|V_{R,h}\|_j&\le C j P(h),\\
     \|E_0[V_{R,h}\mid{\rm out}_t]\|_\infty&\le C P(t),\\
     \|E_0[V_{R,h}-Y_{R,e}\mid{\rm out}_t]\|_\infty
                      &\le C(h/t)^\gamma P(t) .
 \end{aligned}
 \tag{5}
$$
后两式要求物理半径 $t\ge C\max(h,1/R)$，$e$ 从相应中心格点出发。第一式的 $j$ 依赖来自 Wick 上盖，分母可比于 $M(h)^2/P(h)$。后两式用热秩一投影。分开的双端给定两个互不接触的缓冲面，(5) 相乘并用一次替换即得 (3) 的第二行。非负性来自 GKS，中心化后是两份非负系数自旋积之和的协方差。

当 $r\le C_0\max(h,k)$，设 $h\ge k$，把较大的 $V_{R,h}$ 展开成磁平方。先给出距两者均远、半径为 $C_2 h$ 的外部，$C_2$ 足够大。欲证
$$
 \left\| E_0[V_{R,h}(x)V_{R,k}(y)\mid{\rm out}_{C_2h}]
                                    \right\|_\infty\le C P(h)^2 .
 \tag{6}
$$
这里 $E_0$ 为原格临界态。若 $k$ 与 $h$ 可比，用条件绝对矩界和 (5)。否则在较小标签的中心 $y$ 周围把较大的磁窗按二幂剥壳，直到半径 $C_3\max(k,1/R)$ 的实心盒。壳尺度为 $u$ 的部分 $M_u^{\rm shell}$ 及任意剩余部分 $M_{\rm rem}$ 满足
$$
  \|M_u^{\rm shell}\|_j\le C_j (u/h)^3 M(u),\qquad
  \|M_{\rm rem}\|_j\le C_j M(h)
$$
于每个所需固定阶，来自二点行和及 Wick。给定上述外部也成立。按磁平方中较近的壳标号归并，一枚壳乘其自身及更远的总和。对非实心盒，用 (5) 把小标签投影到 $cu$，代价 $C P(u)$。实心盒直接用条件 Hölder 与 (5) 第一行。归还大窗分母后，各壳上界为
$$
     C P(h)^2 (u/h)^3 \frac{P(u)}{P(h)}
                            \frac{M(u)}{M(h)}
            \le C' P(h)^2 (u/h)^{3-d-\beta}.
$$
$3-d-\beta>0$，故可和。大窗的中心化常数用小标签在 $C_2h$ 的投影。由此得 (6)，并得 (3) 的第一行。物理半径超出一时可按固定倍数处理。最后在每个固定 $h,k$ 先取原格极限，用[输入 (4)](input.md)和 (5) 的同壳比较。取固定分离点后才令平滑半径趋零。

还有一项供后用。设 $s=\max(h,k,r,1/R)$，$l\ge C s$。令 $U=V_{R,h}V_{R,k}$。先在半径 $C_2s$ 面上投影，若两端分开则先各自用 (5)，否则用 (6)。所得函数上界 $C P(s)^2$。减去无条件期望后为中心化偶函数。再投影到半径 $l$ 得
$$
            \|E_0[U-E_0 U\mid{\rm out}_l]\|_\infty
                            \le C P(s)P(l).
 \tag{7}
$$
这个估计和[三维配对稿](pair.md)中两个热标的费用相同，哪怕小标签已进入大磁窗内部。
