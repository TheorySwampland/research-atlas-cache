# 增长阶探针在小推进及中段的费用

Lacia，t16v。用[有理组合 (1)–(3)](rational.md)、[增长阶真面图 (1)–(4)](growing.md)、[欧氏小球代表 (1)](amplify.md)、07 [低端替换 (3)–(7)][small]、[能量窗 (1)–(4)][weight]、[原历史读数 (4)–(5)][read]、[全虚度 (1)][sector]及其所列候选输入。这里假设 $c_j(X^{[q]})=1$ 在所用横频上成立，$2\le j\le J$，包括正弦主项为零。单位约定 $X^{[q]}=X_{[1/q]}$。

## 结论

记 $X$ 为实际切线，$r\to\infty,\ Y=X_{[r]}$，$P$ 表第一水平轴动量，$p$ 表水平动量模。置
$$
     r=(\epsilon^{-1}+\epsilon)/\sqrt2,\qquad
     s r^2=1+\epsilon^2,\qquad G=g_X(r),\qquad
      Z_s=e^{(1-s)P_Y}U_Y^+ .
$$
$U_Y^+$ 是 10 固定高通的无穷远磁源。令
$$
          I_r(h;\phi)=G^{-1}\langle H_h\phi,Z_s\rangle
$$
按两份单位的物理等距识别。$Q=J^{1/3}$，$Q\le q\le2Q$，$J\ge64$，$\phi=\phi_{q,J}$ 为有理组合的差波。存在共同的 $\kappa,c>0$，以及 $E(J)=\exp(C(1+J)^B)$ 使
$$
    \boxed{\qquad |I_r(r^\kappa;\phi)|\le E(J) r^{-c} .
      \qquad}                                                       \tag{1}
$$
$E(J)$ 的常数在固定有限个估计中可加大。所有小参数先固定，与 $r,J,q$ 无关。本页未使用任何未知的源密度历史上盖。

## 低端带内表达

取 07 低端稿的 $\chi(P/h)$，在 $P\ge-h$ 为一，在 $P\le-2h$ 为零。对 $0<h<1$，按 $A_X/h$ 的中心区域及其余二幂 $L$ 分片，首片 $L=1$。用 $t=hL$，在 $X^{[t]}$ 的单位坐标加撇，$H=rt$。外测度 $db\,dk/b$ 的换元及磁谱单位因子合为 $g_X(1/t)$。除去该因子后，$\chi(P/h)H_h\phi$ 的一片恰为
$$
 \begin{aligned}
    &\chi(LP')\zeta_L(A')f(Lb')d(t^2 M'^2)g(tk')\\
    &\ \cdot\left[
         \sum_{j=2}^J p_j((q-tk')^2)
            (1-k'/Q')^{2j}A'_{Q'} I'
                [(1+(m'^2+k'^2-2k'Q')/Q'^2)^{-j}]
                                  -\Phi'\right],
           \qquad Q'=q/t .
 \end{aligned}                                                       \tag{2}
$$
$A'_{Q'}$ 是有界横向读数，$A'$ 无下标时为物理能量。$M'^2=2a'b'-k'^2$ 在上行只是光动量乘子。因而与 07 原稿的 $d(h t a')$ 一样，只用固定有限阶半范数；在 $t\le1$ 时可在 $M'^2$ 的非负谱外作一份固定的光滑延拓。额外系数及固定阶导数有 $E(J)$ 上盖。

在 $L\ge16$ 时 $b'\ge c_0>0$，$f(L b')$ 连同固定阶导数有任意所需的 $L$ 逆幂。$L>h^{-1/2}$ 的部分按普通范数舍去。在 $g(tk')$ 支撑上，输入分母按归一后为 $(1+m'^2/(Q'-k')^2)^j$，$\lvert k'\rvert\le |Q'|/4$，故普通质量范数最多是 $1+|Q'|$ 的固定多项式。用正权之和一和滑动幂可知，舍去部分在任意给定的能量图总误差为 $C_n h^n$，$n$ 固定任意大。

在 $L\le h^{-1/2}$ 时 $Q'\ge q h^{-1/2}$。将括号内的 $k'$ 换为零，代价在 $M'\le4$ 的带至多 $E(J)Q'^{-1+\beta-1/2}$。确实对归一后的每个输入作一次分母差商，质量累计至多付 $C Q'^{\beta-1/2}$，固定 $j$ 的微分系数只付多项式。权 $p_j$ 可以不动，仍非负且和一。在 $k'=0$ 的分母上用[全虚度 (1)][sector]中 $d=1$ 的一份共同小复圆盘，先取一个严格正的共同余幂，再用 Cauchy 取 $j-1$ 次导数并除以阶乘。主项在每阶都是
$c_j((X^{[t]})^{[Q']})\Phi'=\Phi'$。因而扣掉 $\Phi'$ 后的范数至多 $C_1^J Q'^{-\eta}$，某共同 $\eta>0$。与 07 低端稿 (7) 同样求和得
$$
       \|\chi(P/h)H_h\phi\|\le E(J)g_X(1/h)h^{\eta_0},
                            \qquad\eta_0>0 .                       \tag{3}
$$
这里只要求充分小的 $h$，门槛取共同常数。

## 用真面导数替换

固定任意 $\gamma>0$ 充分小，稍后按公共余幂选择。对每个固定 $n$，可在 $L\le h^{-1/2}$ 的各带取近似 $z_{h,L}$，使
$$
 \begin{aligned}
   &\left\|(1+A_X)^{1/2}\left(\chi(P/h)H_h\phi-
                  \sum_L g_X(1/(hL)) z_{h,L}\right)\right\|
                                  \le E(J)h^n,\\
   &\|z_{h,L}\|+H\|\mathbf1_{p'\le2/H}z_{h,L}\|
      +H^{1/4}\|e^{-c_1 H p'\vartheta^2}
                    \nabla_{\mathbf p'}\widehat{D'z_{h,L}}\|
                        \le E(J)h^{-\gamma}L^{-D_0}                 \tag{4}
 \end{aligned}
$$
于 $H\ge1$，$\vartheta$ 为水平动量角，$c_1>0$ 固定小，$D_0$ 可取任一预先固定的大数。隐常数可依赖这些固定参数。

具体用 07 低端稿 (3) 的有限 Taylor 式，在 $A'\le4$ 乘掉 $b'^{j+1}$ 后使用。其截到 $l<n_0$ 的项是
$$
        \binom{j+l-1}{l}(-2a'/Q'^2)^l T_{j+l-1,Q'} .
$$
固定 $n_0$ 时，余项由原分母的几何展开和质量累计上盖为
$E(J) Q'^{-2n_0+\beta-1/2}$。这是因为输出端 $M',k',a',b'$ 有界，尾项所用二项式至多 $2^{j+l}$。每个 $T_{j+l-1,Q'}$ 按[小球代表 (1)](amplify.md) 取 $Q'^{-N}$ 精度及 $Q'^\gamma$ 的图上盖，$j+l-1\ge1$。选 $n_0,N$ 足够大，$Q'\ge q h^{-1/2}$，故误差可取任意 $h$ 幂。$b'^{-j-1}$ 留在外窗，按 $f(Lb')$ 的零端快降，固定有限阶乘子代价至多 $E(J)$。具体 $\sup_{x>0} x^{-j-D} e^{-x^{-\gamma_0}/2}\le e^{C_D(1+j)^2}$，$\gamma_0$ 为 $f$ 的固定指数。先在前向谱上以 $|\mathbf P'|\le A'$ 选开关，或按 07 原稿乘 $b'/A'$ 的适配窗，在 $b'=0$ 以平坦性补零。需要低端读数时再除一次 $\sqrt{A'}$ 也一样。对磁点项仍用一枚正高度的有界磁壳。由[能量窗 (4)][weight]，固定阶外窗对预测和角导数只多付 $E(J)$ 及 $Q'^\gamma\le C Q^\gamma h^{-\gamma}$，把 $Q^\gamma$ 吸收进 $E(J)$，得 (4)。这里提升分母阶数不改变所需的能量窗微分阶数。

## 三段求和

写 $h_0=r^{-1+\lambda}$，$0<\lambda<1/4$，选到 $\lambda\beta<(1-\lambda)\eta_0$。令 $0<\kappa<1/4$ 待选。按 [07 原读数的型输运 (4)][read]，在 $h_0\le h\le r^{-\kappa}$，用 $\chi(P/h)$ 替换测试只付 $E(J)$ 乘任意 $r$ 负幂，因被舍部分及其推进微分都在 $P_Y\le-rh$，有 $e^{-c r^\lambda}$ 衰减。推进导数 $-ib\partial_b$ 在 $M,k$ 固定的标架中只作用于外窗，能量及乘子微分上盖至多为 $r$ 的固定多项式乘 $E(J)$。因此 (3) 使初端配对至多
$E(J)r^{\lambda\beta-(1-\lambda)\eta_0}$ 加上述误差。

输运导数用 07 (4) 末行替换为 (4) 的近似，误差 $E(J)r^{\beta+1/2}h^n$，不对近似随 $h$ 求导。随后用原型输运中行及共旋角权，每带代价至多
$$
   E(J)h^{-\gamma}L^{-D_0}
     \frac{g_X(1/t)}G\left(H^{-3/4}+sH+H^{-1}\right)
    \le C E(J)h^{-\gamma}L^{-D_0}H^{\beta-3/4}.
$$
用 $t\le\sqrt h$，$sH\lesssim H^{-1}$。取
$0<\gamma<\lambda(3/4-\beta)/2$，则按 $dh/h$ 积分这一项至多 $CE(J)r^{-\lambda(3/4-\beta)/2}$。

在 $r^{-\kappa}\le h\le r^\kappa$，用[增长阶图 (2)](growing.md)及该式后的低动量、角宽估计，按 07 原读数 (5) 之前的计算，费用除以 $G$ 后至多
$$
        E(J)r^{\beta-3/4}(h+h^{-1})^{B_0}
$$
其中 $B_0$ 共同固定。先取 $\kappa$ 足够小再使 (4) 中 $n\kappa>\beta+2$。$B_0$ 不依赖 $n$。两段误差连同初端的余量均为 $E(J)$ 乘共同负幂，得 (1)。

**界限。** (1) 是小推进到中段的配对，末端仍需测量真实源幅度。这里核对的是 $Q'^\gamma$ 的支付及增长阶的常数，并未将 07 各固定阶的未知常数直接合并为 $E(J)$。

[small]: ../../../20261211-ising-c4-07-radial-comparison/pole/small.md
[weight]: ../../../20261211-ising-c4-07-radial-comparison/pole/weight.md
[read]: ../../../20261211-ising-c4-07-radial-comparison/pole/initial.md
[sector]: ../../../20261211-ising-c4-07-radial-comparison/pole/sector.md
