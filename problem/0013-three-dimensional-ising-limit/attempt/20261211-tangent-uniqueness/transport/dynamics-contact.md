# 单端独立时共同质量按幂次消失

这是[区间热浴](dynamics.md)的一条限制，也适用于没有时间参数的耦合。它不要求两枚切线不同。思路是沿用[固定倍率树](tree.md)的相对平滑，把同一层内的读数逐次作**递增凹变换**。终点读数保持有界二阶矩，但在普通样本上，沿正测度方向的导数会逐层放大。由此给出一族只看上端的递增稀有事件，下端相应得到递减事件。

## 盒内质量的接收条件

记 $Y$ 为任一方差归一实际磁切线，$Y^+,Y^-$ 在 $O=(-2,3)^3$ 上的各自边际相对于 $Y$ 的密度二范数至多为 $M$。假定 $K=Y^+-Y^-\ge0$ 是正测度。取 $Q=[0,1)^3$，$\mathcal B_\rho$ 为边长 $\rho$ 的二幂剖分。有常数 $\delta>0,C<\infty$，对所有这些 $\rho$ 及 $B\in\mathcal B_\rho$，都存在只看本层的事件 $A_B^+,A_B^-$，前者递增，后者递减，满足
$$
 \begin{aligned}
    \Pr(Y^\pm\in A_B^\pm)&\le C\rho^\delta,\\
    E\sum_B K(B)\mathbf1_{\{Y^\pm\notin A_B^\pm\}}
                                  &\le C\rho^\delta .                \tag{1}
 \end{aligned}
$$
单调性对相差正分布的两个输入成立。对任何与它们共同抽样的非负测度 $H$，只要 $E H(Q)\le M$，每一端分别给出
$$
   I_\rho:=E\sum_B\min(H(B),K(B))
        \le C\rho^\delta+
                    E\sum_B H(B)\mathbf1_{\{Y^\pm\in A_B^\pm\}}.     \tag{2}
$$
故若 $H$ 与 $Y^+$ 或 $Y^-$ 中**任一端**独立，则 $I_\rho\le C'\rho^\delta$。只要给定那一端后 $E[H\mid Y^\pm]=E H$ 也足够。

[区间热浴 (1)](dynamics.md)若始终只配 $P$ 上端与 $Q$ 下端，则 $P$ 的整个区间与 $Q$ 上端的联合生成元恰是两个单独生成元之和。从区间独立的平衡初值出发，或取时齐耦合的任意平衡态，它们在同一时刻独立。固定另一方向也一样。独立性传到任意联合场极限。因此这样的单方向时钟不能留下共同子测度，即使同一网格、同一磁源亦然。允许两方向时，(2) 要求每一侧的端点都与对方的正差有足够强的依赖。

## 单层凹变换

以下在 $Y$ 的全空间参考律计算，平移所有核时取偶的非负光滑概率核 $\phi$，支在最大范数单位球内，在半径 $1/2$ 上有严格正下界。写
$$
    A(r)=E|Y*\phi_r(0)|,\qquad \phi_r(x)=r^{-3}\phi(x/r).
$$
按[相对幂](sum.md)，$A(r)/A(s)\le C(s/r)^b$ 于 $r\le s\le1$，$b<3/4$。$\ell$ 表[远端归一泛函](charge.md)，使 $\ell(Y*\phi_r(0))=1$。对半径至多 $2r$ 的局部变量 $V$，有 $|\ell(V)|\le C A(r)^{-1}E|V|$。令 $J(u)=\arctan(\tau u)+L\sqrt{1+u^2}$，按[凸探针](exceptional.md)取固定的小 $\tau>0$、大的 $L$，则 $J$ 凸，前两阶导数有界，且 $U=Y*\phi_r(0)/A(r)$ 满足
$$
           \ell(A(r)J(U))-E J'(U)\ge d_*>0.                         \tag{3}
$$
偶项对左边两项都无贡献。

取充分大的固定二幂 $D$，$r_m=D^m r_0$，$r_0=4\rho$，$n$ 最大使 $r_n\le1/32$。只需处理 $n$ 充分大的情形。记 $A_m=A(r_m)$，取 $V_0=Y*\phi_{r_0}$。在每一步置
$$
 \begin{aligned}
 W_m&=\phi_{r_m}*V_{m-1},&
 c_m&=1-\varepsilon\ell(A_m J(W_m/A_m)),\\
 P_m(w)&=\frac{w-\varepsilon A_m J(w/A_m)}{c_m},&
 V_m&=P_m(W_m)-E P_m(W_m),\qquad p_m=P_m'(W_m).
 \end{aligned}                                                       \tag{4}
$$
$\ell$ 和期望中的局部量取在原点，所有常数均以参考律计算，在实际两端保持同一份。选择小的固定 $\varepsilon>0$ 后有
$$
 \ell(V_m)=1,\qquad \|V_m(0)\|_2\le C_1 A_m,\qquad
           \tfrac12\le p_m\le2,\qquad E\log p_m\ge\gamma>0.        \tag{5}
$$

证明用归纳。每个 $V_m$ 只读半径 $2r_m$ 的输入。由[相对平滑 (3)](tree.md)的单层情形，
$$
         \|W_m(0)-Y*\phi_{r_m}(0)\|_2
                      \le C C_1 D^{-\eta} A_m .
$$
因此 (3) 对 $W_m/A_m$ 仍有半数间隙，前项用 $\ell$ 的一次范数上盖，后项用 $J'$ 的 Lipschitz 界。并有 $|1-c_m|\le C\varepsilon$。于是
$$
 E\log p_m=\varepsilon\left[\ell(A_m J(W_m/A_m))-E J'(W_m/A_m)\right]
                            +O(\varepsilon^2).
$$
预先取 $C_1$ 为原单窗二范数与 $A_m$ 比的上界加一后乘四，再取 $D$ 足够大及 $\varepsilon$ 足够小。$P_m$ 是递增凹函数，Lipschitz 常数至多二，故保持二范数归纳。$\ell(V_m)=1$ 由线性、平移不变及 $\ell(1)=0$ 直接得到。这里不要求中心化后的 $V_m$ 翻号为奇。

## 局部读数的一致指数矩

在进一步放大一次固定的 $D$ 后，某个 $\lambda>0$ 满足
$$
                    E e^{\lambda |V_m(0)|/A_m}\le2                   \tag{6}
$$
对全部层数成立。归纳首项来自 Wick 界。把 $W_m(0)$ 所用的盒剖成宽 $r_{m-1}$ 的小盒 $C$，写 $Z_C$ 为 $|V_{m-1}|/A_{m-1}$ 在 $C$ 上的空间平均。由 (4)、(5) 及核上盖，
$$
             |V_m(0)|/A_m\le C'+C' D^{b-3}\sum_C Z_C .
$$
给小盒染固定有限种颜色，使同色盒各自的 $2r_{m-1}$ 增扩仍相隔足够多倍的 $r_{m-1}$。按[相对混合](../fk/mixing.md)，给定同色其它盒的资料，单盒记录相对原边际的密度有固定上界。此结论可由原格上有限组有界柱测试的比较传递，再用单调类延拓。归纳假设和 Jensen 给 $E e^{\lambda Z_C}\le2$，(5) 给 $E Z_C^2\le C_1^2$。因此对 $0\le u\le\lambda/2$，
$$
      E[e^{u Z_C}-1\mid\text{同色其它盒}]\le C u,
$$
用 $e^{u z}-1\le uz e^{u z}$ 和 Cauchy。对颜色用 Hölder，每种颜色内逐盒使用此式。因颜色数固定，$D$ 充分大使所用 $u$ 至多为 $\lambda/2$。所得指数矩至多 $\exp(C\lambda(1+D^b))$。固定 $D$ 后取 $\lambda$ 充分小即可。这样避免了把绝对值的确定放大倍数一直相乘到最小盒。

## 从外层导数中去掉中心

固定一个中心 $y$。对每个 $m\ge1$ 取任意确定概率核 $\kappa_m$，支在 $B_{3r_m}(y)$，置 $L_m=\int \log p_m\,d\kappa_m$。以下界对这些核一致，
$$
        \Pr\left(\sum_{m=1}^n L_m<\gamma n/2\right)\le C e^{-c n}.   \tag{7}
$$
先记
$$
   Z_m=\frac1{r_m^3 A_m}\int_{B_{8r_m}(y)}|V_m(x)|\,dx .
$$
有固定 $u>0,C_0$ 使
$$
                     E\exp\left(u\sum_{m=0}^n Z_m\right)
                                 \le e^{C_0(n+1)} .                  \tag{8}
$$
事实上 (4) 与核上盖给
$$
 Z_m\le C+ C D^{b-3} Z_{m-1}
        +\frac{C}{r_m^3 A_m}
          \int_{B_{9r_m}(y)\setminus B_{8r_{m-1}}(y)}
                            |V_{m-1}(x)|\,dx .
$$
最后一项只读内半径 $6r_{m-1}$、外半径 $10r_m$ 的环带，由 (6) 及 Jensen 有固定指数矩，常数可依已固定的 $D$。环带分隔固定多个层次后，按[相对混合](../fk/mixing.md)逐带剥离，其联合律相对边际乘积的密度至多为常数的带数次方。按余数类用 Hölder，$Z_0$ 单独用一次 Hölder 即可。由于 $C D^{b-3}<1/2$，逐层相加吸收得到 (8)。

固定大整数 $k$。对 $m\ge k$，在计算 $L_m$ 时把 $V_{m-k}$ 在 $B_{8r_{m-k}}(y)$ 内置零，再照旧经过后续各步，所有中心化常数仍固定，所得量记 $L_m^{[k]}$。它只读半径 $6r_{m-k}$ 至 $6r_m$ 间的环带，且
$$
            |L_m-L_m^{[k]}|\le C(2D^{b-3})^k Z_{m-k}.               \tag{9}
$$
确实，$k-1$ 次变换各自 Lipschitz 常数至多二，末层卷积核的上界是 $C r_m^{-3}$，$w\mapsto\log P_m'(w)$ 的 Lipschitz 常数至多 $C/A_m$。用 (8) 和指数 Markov 界，取固定 $k$ 足够大，使总替换误差超过 $\gamma n/8$ 的概率至多 $C e^{-c n}$，且单项期望变化至多 $\gamma/16$。前 $k-1$ 项只花固定常数。其余截断项一致有界，按指标模 $k+d$ 分组。同一组的环带间距可由 $d$ 取大，使相对边际乘积的密度至多 $(1+\xi)^{\#\text{组内项}}$，$\xi$ 可任意小。逐组在独立边际下用 Hoeffding 上盖，再取 $\xi$ 小于所需的指数率，得到 (7)。

## 凹性给出的盒下界

在 (4) 中代入 $Y^+,Y^-$。记 $\Delta$ 为两端输出之差。凹性与单调性给
$$
        \Delta V_m\ge p_m(Y^+)\,\phi_{r_m}*\Delta V_{m-1}\ge0 .
$$
取固定非负光滑 $g$，在 $Q$ 的 $1/4$ 邻域内恒等于一，支撑在 $O$ 内留有固定余量。对每个 $B$ 令 $z_0$ 在 $B$ 中均匀，$z_m-z_{m-1}$ 以密度 $\phi_{r_m}$ 依次独立抽取，仅作为确定积分的辅助变量。从 $B$ 出发总位移小于 $1/4$，故 $g(z_n)=1$。在 $z_0\in B$ 时 $\Delta V_0(z_0)\ge c\rho^{-3}K(B)$。把前式逐层积分并用 Jensen 得
$$
   \int g\,\Delta V_n\ge
         c\sum_B K(B)\exp\left(\sum_{m=1}^n
                    \int\log p_m(Y^+)(z)\,d\kappa_{m,B}(z)\right),
$$
$\kappa_{m,B}$ 为辅助 $z_m$ 的律，满足 (7) 的支撑条件。取指数中和小于 $\gamma n/2$ 为 $A_B^+$。每个 $p_m$ 对输入递减，故事件递增。由 (7) 及边际密度二阶界，其实际概率至多 $C e^{-c n/2}$。左端期望由 (5)、密度二阶界及 $r_n\ge1/(32D)$ 一致上盖，故事件以外的总质量期望为 $O(e^{-\gamma n/2})$。对 $-Y^-\ge -Y^+$ 同作一次，得到 $A_B^-$。因 $n$ 与 $\log(1/\rho)$ 成正比，(1) 得证。

## 每一端的信息费用

若 $h=EH(Q)>0$，对每端定义概率
$$
 \Gamma^\pm(B,dv)=h^{-1}E[H(B)\mathbf1_{\{Y^\pm\in dv\}}],
 \qquad
 \Gamma_0^\pm(B,dv)=h^{-1}E H(B)\,\mathcal L(Y^\pm)(dv).
$$
选取事件 $v\in A_B^\pm$，其在 $\Gamma_0^\pm$ 下概率至多 $C\rho^\delta$，在 $\Gamma^\pm$ 下至少为 $(I_\rho-C\rho^\delta)_+/h$。对这一枚二元试验用相对熵下界，
$$
  \mathsf D(\Gamma^\pm\Vert\Gamma_0^\pm)\ge
     h^{-1}(I_\rho-C\rho^\delta)_+
                (\delta\log(1/\rho)-\log C)_+ -\log 2 .             \tag{10}
$$
故只要沿一列有正的共同质量下界，两端各自都需至少对数阶的信息。这里费用只读一份由 $H$ 抽出的盒标签和对方的一端。
