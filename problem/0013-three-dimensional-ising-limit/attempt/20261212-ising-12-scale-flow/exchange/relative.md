# 两个不相嵌外盘的共同相位

Lacia，ising-12。沿用[实外盘 (1)、(3)–(4)](../sphere/outside.md)、[任意标架 (1)](turn.md)、[零旋转 (4)](jet.md#缩放的模谱)及所列上游候选前提。固定一枚题定实际磁切线。对每个外盘都使用同一个原坐标的 $L_R$，只有证明中暂时换到各自适配楔。

## 向量极限

取实外盘稿的任意有限多个外盘 $D'_{j,R}\supset D_R$，每份的六参数 $\alpha,\beta,a,b,y_+,y_-$ 各趋于有限数。无须不同外盘间互相包含。对每份独立取固定 $p=1-t/R^2,\ \Re t>0,\ |q|<1$，记 $b'_R(t,q)$ 为实外盘稿的四分之一次模幂向量，省去外盘下标。在该稿的共同坐标 $Q_y=u(Y^2+\kappa)$，$u$ 为 $V$ 的正动量，置

$$
  r_+=\frac{(Y+y_+)^2+\kappa}{4\alpha}-\frac a2,\qquad
  r_-=\frac{(Y-y_-)^2+\kappa}{4\beta}-\frac b2,\qquad
  \eta=\Psi(U=i(1-q),V=it,x=0).
$$

则有真实物理向量强收敛

$$
    \boxed{\quad
         L_R b'_R(t,q)\longrightarrow
                 e^{u[(1+i)r_++(1-i)r_-]}\eta .
          \quad}                                                    \tag{1}
$$

故所有不同外盘之间的 Gram 项也由 (1) 同时给出。相位依赖两顶点的差，而范数只读两顶点的和。若 $r_+^{(j)}+r_-^{(j)}$ 相同而 $r_+^{(j)}-r_-^{(j)}$ 不同，同一磁窗的范数可以相同，向量间仍有确定的酉因子。

## 在适配楔中保留右常值相位

记 $g_R$ 为实外盘稿的坐标变换，即原空间转角 $-\mu_R/R$，再作 $y$ 方向 $\sinh\beta_R=\sigma_R/R$ 的推进，最后平移 $(-T_0,-X_0,0)$。以 $V(g_R)$ 记 Poincaré 酉。固定外盘，写

$$
       h_R=L_R V(g_R)b'_R(t,q),\qquad
       D=d_++d_-,\qquad d_+=1/(4\alpha),\quad d_-=1/(4\beta).
$$

原相对盘在适配楔中由两份纵向跨度给出，是原点相切的静止盘再经沿 $x$ 的推进。该推进保持楔。因此相对模酉作 $L_R$ 共轭后符合[任意标架 (1)](turn.md)，两有效系数分别趋 $d_+,d_-$。在 $z=-i\pi/2$，其极限为

$$
                    T=e^{-D Q_y+i(d_--d_+)Q_y}.
$$

记有限半径的中点算子为 $T_R$。由嵌套条带及同一磁窗延拓，实外盘稿 (3)–(4) 给

$$
      T_R h_R\longrightarrow \eta'=e^{-uh+u\sigma Y}\eta,
           \qquad \|h_R\|\longrightarrow \|e^{D Q_y}\eta'\|,
           \qquad h=(a_0+b_0)/2 .
$$

开盘例外半径的范数同样用该稿的夹逼。由 $T_R^*\to T^*$ 强收敛，每个 $h_R$ 的弱聚点均为 $T^{-1}\eta'$，因为 $T$ 单射。范数收敛即给

$$
            h_R\longrightarrow e^{(D+i(d_+-d_-))Q_y}\eta' .          \tag{2}
$$

此处使用了单独的范数定值，不从 $T_R$ 的收敛直接推出无界逆收敛。

## 回到同一标架

固定外盘的参数极限记为

$$
  \mu=\frac{y_+}{2\alpha}+\frac{y_-}{2\beta},\quad
  \sigma=\frac{y_+}{2\alpha}-\frac{y_-}{2\beta},\quad
  a_0=a-\frac{y_+^2}{2\alpha},\qquad b_0=b-\frac{y_-^2}{2\beta}.
$$

$L_R V(g_R)L_R^*$ 有有限极限。事实上记 $J=[L_y,L_x]$ 为从 $x$ 转向 $y$ 的实转角矩阵，则
$\operatorname{Ad}(\exp((\log R)L_y))J/R\to(J+L_x)/2$，故转角部分趋 $e^{-i\mu N}$。$y$ 向小推进与 $L_R$ 对易，趋于单位元。最后平移的 $U,V,x$ 分量分别为 $-T_0/R,-RT_0,-X_0$，极限为 $0,(a_0-b_0)/2,0$。所以

$$
       L_R V(g_R)L_R^*\longrightarrow
              e^{iu(a_0-b_0)/2}e^{-i\mu N},\qquad N=uY .
$$

后一规范可由零旋转 $x\mapsto x+\tau U/2$，
$V\mapsto V+\tau x+\tau^2 U/4$ 核对。它使磁波的横动量参数 $k$ 替换为 $k-\tau u$，在横向逆 Fourier 中即乘 $e^{i\tau uY}$。一般光向标架的同式由零旋转对 $Y$ 的定义给出。

在 (2) 作用上述极限的伴随，所得实指数除以 $u$ 等于
$D(Y^2+\kappa)-h+\sigma Y=r_++r_-$，虚指数除以 $u$ 等于

$$
       (d_+-d_-)(Y^2+\kappa)+\mu Y-(a_0-b_0)/2=r_+-r_- .
$$

证得 (1)。特别仅把两侧顶点分别平移 $-a/R,b/R$ 时，极限相位为 $e^{-iu(a-b)/2}$，与适配楔时间原点的平移一致。以上未对两份外盘互相给出有限半径的模包含，也未处理无界外盘参数。

## 不相嵌盘之间的实模酉

下面的实酉结论还可去掉各盘包含原盘的限制。只需两顶点仍按实外盘稿六参数给出，各自参数有有限极限，$\alpha,\beta$ 极限严格正。分别按上式取 $P_{j,\pm}=u r_{j,\pm}$，它们作为同一联合谱上的实函数强对易，可有负值。令

$$
      B_R=L_R K_W L_R^*,\qquad T_{j,R}=L_R K_{D'_{j,R}} L_R^*,
      \qquad Z_{j,R}(s)=e^{-isB_R}e^{isT_{j,R}} .
$$

则有实 $s$ 紧段上局部一致强收敛及伴随强收敛

$$
   \boxed{\quad Z_{j,R}(s)\longrightarrow
          Z_j(s)=e^{i[(e^{-s}-1)P_{j,+}-(e^s-1)P_{j,-}]} .
      \quad}                                                       \tag{3}
$$

因此任两盘间 $e^{-isT_{k,R}}e^{isT_{j,R}}$ 的强极限为 $Z_k(s)^* Z_j(s)$，即用 $P_{j,\pm}-P_{k,\pm}$ 替代 (3) 中的两项。

证明。适配楔的两个顶点方程及隐函数雅可比只用 $\alpha,\beta>0$，故上述 $g_R$ 及各项极限仍成立。省略 $j$，令 $F_R=L_R V(g_R)L_R^*$，$\widetilde U_R(s)$ 为适配楔中的相对条带乘子经 $L_R$ 共轭后的值。则

$$
    Z_R(s)=
      \underbrace{e^{-isB_R} F_R^* e^{isB_R} F_R}_{W_R(s)}
                             F_R^*\widetilde U_R(s)F_R .
$$

第二部分的极限由[任意标架 (1)](turn.md)给出，因 $F_R$ 极限与 $Q_y$ 对易，所得为 (3) 中用 $d_\pm Q_y$ 替代 $P_\pm$ 的指数。第一部分是常规 Poincaré 群元。写 $\delta=(a_0-b_0)/2$，$C_s=\cosh s$，$S_s=\sinh s$。在未作 $L_R$ 推进的坐标中，$g_R$ 的 Lorentz 部分为 $1+Z/R+o(1/R)$，平移部分为 $v/R+o(1/R)$，其中
$$
            Z=\sigma L_y-\mu J,\qquad v=(\delta,h,0).
$$
$\Lambda_x(-s)g_R^{-1}\Lambda_x(s)g_R$ 的一阶项分别为
$Z-\operatorname{Ad}(\Lambda_x(-s))Z$ 及 $v-\Lambda_x(-s)v$。在实 Lie 代数中取余项后再以 $L_R$ 共轭，伴随矩阵范数只有 $O(R)$。由 $[L_x,L_y]=-J$，$[L_x,J]=-L_y$，得到

$$
     W_R(s)\longrightarrow
        \exp i\{[(C_s-1)\mu-S_s\sigma]N+
                         [(1-C_s)\delta+S_s h]u\}.
$$

这些实群参数的极限也成立于任意固定阶 $s$ 导数。把 $N=uY$ 和 $\mu,\sigma,\delta,h$ 的表达式代回即得 (3)。全程只对适配楔使用嵌套条带。

对固定前管单磁波 $\xi$，还有普通域上的强极限

$$
    \boxed{\quad e^{-isB_R}(B_R-T_{j,R})e^{isB_R}\xi
             \longrightarrow (e^{-s}P_{j,+}+e^s P_{j,-})\xi .
        \quad}                                                      \tag{4}
$$

确实 $Z_{j,R}(s)^*\xi=F_R^*\widetilde U_R(s)^* F_R W_R(s)^*\xi$。最后两份 Poincaré 变换把磁点送进一共同前管紧集，且实参数各固定阶导数收敛。[任意标架稿 (5)](turn.md#对固定磁波的实模时间导数)及其中的复磁点参数导数于是给 $Z_{j,R}(s)^*\xi$ 的强导数收敛。用[固定磁波导数稿](../speed.md)末段的实轴乘法即得 (4)。相减便给任意两盘的普通模差在同一输入上的读数。

若 $D'_{j,R}\subset D'_{k,R}$ 且取相容的实空间包含，则 $P_{j,\pm}-P_{k,\pm}\ge0$。例如过去端满足 $\alpha_k\ge\alpha_j$ 和
$(y_{+,k}-y_{+,j})^2\le2(\alpha_k-\alpha_j)(a_k-a_j)$，直接完成平方即可，未来端同理。此时两盘的相对模酉还有开条带的强极限，即将 (3) 中的 $s$ 换成 $z$，两荷仍取上述差。事实上有限半径和候选极限都为解析收缩，实边任一紧段上强收敛，对作用在固定向量上的差用该段的调和测度及两常数定理即可，伴随作反全纯同证。非嵌套时未声称该带内收缩。

## 下边的两份模共轭

还可在 (3) 的实边之外同时控制另一条边。记 $J_{j,R}$ 为原盘 $D'_{j,R}$ 的模共轭，仍未作 $L_R$ 搬运。则

$$
   \boxed{\quad L_R J_{k,R}J_{j,R}L_R^*\longrightarrow
       e^{2i[(P_{j,-}-P_{k,-})-(P_{j,+}-P_{k,+})]} .\quad}           \tag{5}
$$

更一般地，在左侧按两份盘的模群取
$L_R e^{-isK_{D'_{k,R}}}J_{k,R}J_{j,R} e^{isK_{D'_{j,R}}}L_R^*$，
极限仍是 (3) 的差公式，将 $s$ 换成 $s-i\pi$。所以有实空间包含时，上节的开带强收敛可推至闭带局部一致，按双边 Poisson 积分即可。

说明这里所需的楔反射。令 $\rho(t,x,y)=(-t,-x,y)$。对连通 Poincaré 群有

$$
                       J_W V(g)J_W=V(\rho g\rho).
$$

只需该式在近单位元成立，以下给一个由局域图推出的验证。取固定紧含楔的小菱形，以略小内菱形的局域元在近单位群上磨光，得 $v=A\Omega$。对任一实 Lie 代数元 $Z$，以群光滑测试配对，在 $0\le\Im z\le\pi$ 延拓
$$
       e^{izK_W}dV(Z)v
           = dV(\operatorname{Ad}(\Lambda_x(z))Z)e^{izK_W}v .
$$
右侧把导数移至测试，系数作复线性延拓。左侧的导数向量在 Tomita 图中，因小支撑群磨光同时磨光 $A^*\Omega$。两边由实轴恒等和边值唯一性相等，取 $z=i\pi$ 即得右端的 $\operatorname{Ad}(\rho)Z$。将 $v$ 换成 $V(\exp(tZ))v$，小实段上仍在楔内。由同一微分式，在光滑测试上微分后消去两项，得到
$$
    e^{-\pi K_W}V(\exp(tZ))v=
                  V(\rho\exp(tZ)\rho)e^{-\pi K_W}v .
$$
左侧按 Tomita 等于 $J_W V(\exp(tZ))A^*\Omega$。去磨光，$A^*\Omega$ 由固定内菱形的真空循环性稠密，得楔反射式。这里仅识别模共轭在几何群上的作用。

现在把 (3) 的左边换成
$L_R e^{-isK_W}J_WJ_{j,R}e^{isK_{D'_{j,R}}}L_R^*$。
原分解中的 $\widetilde U_R(s)$ 换成 $\widetilde U_R(s-i\pi)$，而 $W_R(s)$ 的群元在共轭 $L_R$ 之前换成
$$
        \Lambda_x(-s)\rho g_R^{-1}\rho\Lambda_x(s)g_R .
$$
因为 $\operatorname{Ad}(\rho)$ 在 $L_y,J$ 上均取负号，且 $\rho v=-v$，原一阶计算恰把 $C_s,S_s$ 同时换成 $-C_s,-S_s$。于是在 (3) 中正好以 $s-i\pi$ 替代 $s$，所有参数的实紧段一致性保持。两盘的下边值按第 $k$ 份取伴随后相乘，得到所述差公式，取 $s=0$ 即 (5)。
