# 双磁波端点层只付一枚高频磁腿

Lacia。固定一条实际切线，采用[负转移 (1)–(7)](negative.md)、[双磁波 (1)–(3)](../shellflux/pair.md)、[双坐标 (1)–(5)](../shellflux/shift.md)、[内长度及磁质量 (1)–(2)](../light/scalar.md)和 02 [端层 (1)][layer]的候选输入。这里在任意小的**正**端层宽度上估计实际磁幂，不先用统一上幂替换两腿。

## 结论

取横窗 $I<J$ 分离，$\eta\in C_c^\infty(I\times J)$，$r=z-y,\ \ell=Y-y$。对固定 $H\in C_c^\infty(\mathbb R)$、$0<d\le d_0$ 记
$$
 \begin{aligned}
 b_d(v)&=\int e^{-iv\ell}H(\ell/d)\,\eta(y,z)
                         \zeta_{y,z}(Y)\,dy\,dz\,dY ,\\
             h(T)&=h_X(T)=\sqrt{K_X(1/T)/T},\qquad
                   D_T=(1+M^2/T^2)^{1/2}.
 \end{aligned}
$$
这里 $\zeta$ 是采用 $b$ 为纵动量的、去真空的双磁波。可取 $d_0>0$ 只依赖横窗及 $H$ 支撑。对 $T\ge1,\ |v|d\le C_0$，
$$
 \boxed{\begin{aligned}
    \|D_T^{-1}b_d(v)\|&\le C h(T) h(T\sqrt d),\\
    \|D_T^{-1}(b_d(v)-b_d(0))\|&\le C |v|d\, h(T) h(T\sqrt d).
 \end{aligned}}                                                    \tag{1}
$$
常数只用有限阶测试半范数。可将左边的 $D_T^{-1}$ 换成 $\mathbf1_{M\le T}$，或任意 $D_T^{-s}$，$s>2\delta_+$。当 $d=T^{-2}$ 时只有 $h(T)$ 的代价。当 $d\ll T^{-2}$，第二因子还衰减。右端层用相反次序和对应端点相位。

## 有界总带中的正转移

取固定光滑纵向转移窗 $\vartheta\in C_c^\infty((0,\infty))$，横向 $i\in C_c^\infty(I)$。记 $A$ 是零面磁点按 $\widehat l_+(p,y)=\vartheta(p)i(y)$ 所作的型。取 $b$ 有固定上端 $B$，允许到零，下文所有物理投影均含这份上端。对 $T\ge1$，
$$
             \|\mathbf1_{a\le T^2} A\mathbf1_{a\le 8T^2}\|
                              \le C h(T).                           \tag{2}
$$
如两端只记 $a$ 投影，仍隐含 $b$ 上端。这里无需两个法向带分离。用[负转移稿 (2)–(4)](negative.md#把转移放到固定矩形)的归一化，置 $l_0=1/T$，缩放后 $a'=a/T^2,\ b'=b,\ k'=k/T$。对 $A^*$ 取覆盖这两端全部 $a',k'$ 差集的光滑紧频率窗，保留严格负的 $b'$ 转移。故存在固定小 $\tau>0$，$b'+\tau a'$ 严格下降。带内共同横平移的平方和上盖即该稿 (4)，只需下降及类空交换子快降，不用伴随消灭一侧。对 $I/l_0$ 用一次 Cauchy 即付
$$
                 C g_X(l_0)l_0\, l_0^{-1/2}=C h(T)
$$
其中 $g_X(t)=\sqrt{K_X(t)}$。对伴随取范数即为 (2)。这个证明和下一段的异带上盖允许两端再乘任意模不超过一的 $a$ 乘子。

## 一只低纵频的旁腿

令 $\rho$ 为固定光滑紧窗，可以在零处非零。给 $j\in C_c^\infty(J)$，在 $b'>0$ 的磁表示中置
$$
          \psi_d(b',k')=\rho(b'/d)\widehat j(k')J_X1 .
$$
它先在 $a'$ 有上端的带内定义，本节撇号仅标记右磁腿。由 $M^2+(k')^2=2a'b'$，对所有 $L\ge1$，
$$
       \|\mathbf1_{a'\le L^2}\psi_d\|^2
        \le C\int_0^{C d} h(C L\sqrt{b'})^2\,\frac{db'}{b'}
         \le C' h(L\sqrt d)^2.                                    \tag{3}
$$
这里用 $\int|\widehat j|^2$，末步用正的磁下幂 $\delta_->0$。不按零质量原子处理 $b'=0$。

令 $\vartheta$ 在 $b\in[1,2]$ 减去上述 $b'$ 支撑的差段恒一，取 $d_0$ 充分小，使其仍在正紧段。则
$$
       \|\mathbf1_{\{a\le T^2,\,1\le b\le2\}} A\psi_d\|
              \le C h(T)h(T\sqrt d).                              \tag{4}
$$
$a'\le8T^2$ 由 (2)–(3) 得到。对 $a'\asymp L^2$、$a'\ge 8T^2$ 用[负转移 (1)](negative.md)的首行于 $A^*$，每带付
$C_\epsilon L^{\beta-1+\epsilon}h(L\sqrt d)$。对 $L$ 二幂求和用 $\beta+\delta_+<1$。这也给 (4) 的高端范数收敛。没有假定 $A$ 在全物理空间有界。

## 识别为端点截断

令 $\theta$ 是在 $I$ 邻域为零、在 $J$ 邻域为一的光滑有界剖面，$P=bG_\theta$，$G_\theta$ 按实验室坐标读。$\Psi_{i\otimes j}$ 在固定 $b$ 的截面为 $\zeta_{i\otimes j}$。对 (4) 左边的物理输出，有
$$
  \mathbf1_{\{a\le T^2,\,1\le b\le2\}} A\psi_d
       =\mathbf1_{\{a\le T^2,\,1\le b\le2\}}\rho(P/d)\Psi_{i\otimes j} .
                                                                    \tag{5}
$$
等式先在固定 $T,d$ 读。两磁点分别在 $u=0$ 上有两个独立的 $v$ 坐标。按[真实位移 (1)](../shellflux/shift.md#可直接使用的式子)和整体平移，两个相位的生成元为 $b-P,P$。用 $\vartheta,\rho(\cdot/d)$ 的 Fourier 原像积分，得右边且可去掉 $\vartheta(b-P)$。真空项已由输出 $b$ 窗排除。

核对这个积分同左边的能带定义。可以先把两点在 $u$ 上各乘宽 $\epsilon$ 的光滑近似单位，横窗不动，两个 $v$ 窗仍为 Schwartz。这时按 Hilbert 乘积插入中间能带，所得恰为左边另在中间和转移的 $a$ 上各乘一枚趋于一的有界因子。高端求和同 (4)。另一方面，$|v_y|+|v_z|>\epsilon^{-1/2}$ 部分的作用为任意逆幂小量，因实时间两场的温和半范数只多付 $\epsilon^{-1}$ 的固定次幂。在余处两点始终类空且有共同正的类空间隔下界。固定紧能量输出的点核及其一阶导数在那里对 $v_y,v_z$ 至多多项式增长。具体把纵坐标按单位盒分割，在每盒用略大的纵盒、固定稍大的分离横盒和 $u$ 宽 $c/(1+|v_y|+|v_z|)$ 的类空截断。按[类空核光滑性](../shellflux/shift.md)中两份互斥锥的 Fourier 证明，任一固定光滑阶只支付截断的有限阶 Schwartz 半范数，因而正是多项式上盖。故可在该部分取点核极限，再按纵窗快降积分。这给 (5)，无需在 $b'\downarrow0$ 把单磁点本身看作普通向量。

按端点剖面，$\rho(P/d)$ 在右边的波上即为 $\rho(b\ell/(rd))$。要取得 $H(\ell/d)$，可在固定稍大 $b,r$ 盒中将 $H(rt/b)$ 关于 $b,r$ 作 Fourier 级数，$t$ 为第三个参数。系数是有共同紧支且每个固定阶快降的 $\rho(t)$，$b$ 相位留在输出，$r$ 相位并入横窗。一般 $\eta$ 也按横窗作光滑张量分解。以上 (2)–(4) 都只用固定有限阶，故能相加。于是
$$
       \|\mathbf1_{K_*\le T}\zeta_{H,d}\|\le C h(T)h(T\sqrt d)
$$
其中 $\zeta_{H,d}$ 已在 $Y$ 端插入 $H(\ell/d)$。确实 $K_*^2=M^2+k^2=2ab$，在 $1\le b\le2$ 上 $K_*\le T$ 蕴含 $a\le T^2$，截面与 $b$ 无关。对较大 $K_*$ 二幂分带即有 $(1+K_*^2/T^2)^{-s/2}$ 版，用 $s>2\delta_+$。

最后以覆盖 $Y$ 支撑的固定光滑紧窗作积分。由 Fourier 对偶，内部 $D_T^{-s}$ 估计只多付常数。将 $H(t)$ 依次改为 $e^{-ivdt}H(t)$ 及 $(e^{-ivdt}-1)H(t)$，后一份固定阶半范数有 $C|v|d$ 增益，得到 (1)。

[layer]: ../../20261211-ising-c4-02-entropy/ray/layer.md
