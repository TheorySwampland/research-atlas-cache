# 邻近光方向上的共同指数图逼近

ising-12，Lacia。三维单位键最近邻、精确临界、零场、无限自由态。固定任一枚实际磁切线 $X$ 的增广网。用本端[嵌套条带 (1)、(4)](../strip.md)及所引单侧仿射关系，t16x [楔与内菱形](../../20261211-ising-kac-fold/modular/wedge.md)的 Poincaré 协变、楔模推进、真空循环分离性和全部候选前提。以下不要求参考磁质量列满射，也不要求处理整锥的标准部分。

## 结论

给定未来零方向 $n=(1,\mathbf n)$，$|\mathbf n|=1$，以空间旋转搬运 $W=\{u<0<v\}$、$C_c=W_c^+$、$B=K_W$、$Q=Q_+$，记作 $W_n,C_{n,c},B_n,Q_n$。规定 $K_M=-(2\pi)^{-1}\log\Delta_M$。于是
$$
  \mathcal M(C_{n,c})=\operatorname{Ad}(e^{icQ_n})\mathcal M(W_n),
       \qquad e^{itB_n}Q_n e^{-itB_n}=e^t Q_n .
$$

固定 $c>0$，取 $A$ 属于某个紧含 $C_{n,c}$ 的局域代数。即其定位闭包在 $C_{n,c}$ 的内部，亦允许任意有限个这样的小菱形的并，允许其代数内任意有界元。令
$$
       \xi=e^{-\pi B_n/2}A\Omega .
$$
则有开方向邻域 $I\ni n$ 和 $c'>c$ 使
$$
 \boxed{\quad
     \sup_{m\in I}\|e^{c' Q_m}\xi\|
                      \le C_{A,c}\max(\|A\Omega\|,\|A^*\Omega\|),
     \qquad
     e^{c Q_m}\xi\to e^{c Q_n}\xi\quad(m\to n).
       \quad}                                                       \tag{1}
$$

常数和邻域只需依赖于定位和 $c$。此外这族 $\xi$ 是 $e^{c Q_n}$ 的图核。因此任取有限多列 $m_{j,R}\to n$，任取 $v\in\operatorname{Dom}e^{cQ_n}$，有**同一列** $v_R$ 满足

$$
  \boxed{\qquad
     v_R\to v,\qquad e^{cQ_{m_{j,R}}}v_R\to e^{cQ_n}v
                            \quad\text{对所有 }j .
          \qquad}                                                   \tag{2}
$$

特别两个方向如[横向推进 (5)](../strip.md#共向极限)时，两个荷的公共权 $c$ 可任意固定。方向前再乘趋向一的正系数也可，使用 (1) 的真余量。这里不交换 $c\to\infty$ 和 $R\to\infty$。

## 复推进的一小片

令 $G=SO_0(1,2)$，$U$ 为其酉实现，$L$ 为 $n$ 向楔推进的实 Lie 代数元，$U(\exp tL)=e^{itB_n}$。写 $x=A\Omega$，$M=\max(\|x\|,\|A^*\Omega\|)$。对所有充分靠近单位元的实 $h\in G$，$U(h^{-1})x$ 仍定位于 $W_n$，满足
$\|e^{-\pi B_n} U(h^{-1})x\|\le M$。
在 $0<t<\pi$ 的任一内紧段，沿 $\exp(itL)$ 有局部全纯向量

$$
    \mathcal F(g\exp(itL)h^{-1})
                 = U(g)e^{-t B_n}U(h^{-1})x,\qquad
           \|\mathcal F\|\le M                                     \tag{3}
$$

其中 $g,h$ 是充分近单位的实 Lorentz 元。只需一条实紧参数线段的小邻域，不要求整个复 Lorentz 群作用于真空 Hilbert 空间。

说明坐标和全纯性。令 $h$ 变化于 $\exp(\mathfrak p)$ 的小片，$\mathfrak p$ 为 $\operatorname{ad}L$ 的 $1,-1$ 特征实直线之和。对群元的微分右平移回单位元，在 $(1,t,1)$ 依次得到
$$
      \mathfrak g,\qquad i\mathbb R L,\qquad
                  -\operatorname{Ad}(\exp(itL))\mathfrak p .
$$
最后两个实方向的虚部系数为 $\pm\sin t$，故这六个实方向给复群的坐标。缩小邻域可沿所需紧段统一使用，因沿紧段参数线单射。允许一般 $h$ 时其额外一维是与 $\exp(itL)$ 对易的实推进，可移至左边，公式不变。

先对 $A$ 用近单位紧支群核磨光，保持共同定位余量。对群光滑测试配对，(3) 的实微分存在，$h$ 导数在 $e^{-\pi B_n}$ 图内也存在，由磨光和 Tomita 关系。对 $v=U(h^{-1})x$ 和任一实 Lie 代数元 $Z$，有弱式
$$
        e^{-tB_n}dU(Z)v
           =dU(\operatorname{Ad}(\exp(itL))Z)e^{-tB_n}v .
$$
确实将 $it$ 换成实参数时是群微分，在 $0<\Im z<\pi$ 时右槽导数移至群光滑测试，系数按复线性保留。两边作为标量函数从同一实边值解析，遂相等。因而 (3) 的微分正是对上述右平移后的 Lie 代数元施以复线性的 $dU$，左边的 $g$ 只再作一次实伴随。满足 Cauchy–Riemann 方程。范数界由谱 Hölder，故得向量全纯。去磨光时以非负近似单位核保持同一上盖，对实坐标的每一点有 Tomita 图收敛，标量正规族给 (3)。亦可只用已磨光向量作以下图核。

取 $\beta<\pi/2$，接近 $\pi/2$，在 $\pi/2-\beta\le t\le\pi/2$ 应用 (3)。对一切充分接近 $n$ 的 $m$，复曲线
$$
             w\longmapsto
           \exp(-w L_m)\exp(i\pi L/2),\qquad w\in i[0,\beta]
$$
留在上面坐标邻域内，并可扩为一开邻域。$w$ 为近零实数时 (3) 给 $e^{-iwB_m}\xi$。沿虚轴作解析延拓，用 $B_m$ 的紧谱测试识别，得

$$
         e^{\beta B_m}\xi
             = U(g_m)e^{-t_m B_n}U(h_m^{-1})x,\qquad
        (g_m,t_m,h_m)\to(1,\pi/2-\beta,1)\quad(m\to n).
                                                                    \tag{4}
$$

这里从紧谱配对和右侧有限范数得到左侧的无界指数域。

## 恢复截锥的模图

由紧含性，先定 $d>c$ 和 $a>0$，使对 $|u|\le a$，$\exp(uL)$ 搬运后的定位仍紧含在 $C_{n,d}$。所有 $g,h$ 及 $m$ 充分靠近 $1,1,n$ 时，$g\exp(uL)h^{-1}$ 搬运后的定位在 $C_{m,d}$。这一步只用一个实小段。

在 $0<\Im z<\pi$ 取
$$
       f_m(z)=U(g_m)e^{iz B_n}U(h_m^{-1})x,\qquad
       T_m=K_{C_{m,d}} .
$$
函数范数至多 $M$。在实边 $|u|\le a$ 上，$\|e^{-\pi T_m} f_m(u)\|\le M$。故对 $N>0$，

$$
         \|\mathbf1_{T_m\le-N}f_m(it_m)\|
                     \le M e^{-\pi\omega(it_m) N},
$$

其中 $\omega$ 是底边区间 $[-a,a]$ 在该条带的调和测度。只须投影后与单位测试配对再用两常数定理。先使 $\beta$ 足够接近 $\pi/2$，使 $d\sin\beta>c$ 且 $\omega(i(\pi/2-\beta))>3/4$，再取 $m$ 足够近。则 $\pi\omega(it_m)-\beta$ 有共同正下盖。这给

$$
       \|e^{-\beta T_m}e^{\beta B_m}\xi\|
                     \le C M,                                     \tag{5}
$$
由 (4) 和负谱尾积分。

最后用单侧嵌套条带，若 $v\in\operatorname{Dom}e^{-\beta T_m}$，则
$$
      e^{-\beta B_m}v
         =e^{i(e^{i\beta}-1)d Q_m}e^{-\beta T_m}v .
$$
可先对 $T_m$ 紧谱向量用条带式，再由闭图去截断。把 (5) 中的 $v=e^{\beta B_m}\xi$ 代入，得到 (1) 第一项，$c'=d\sin\beta$。有限谱的连续截断用方向酉强连续性，高谱用 $c'-c>0$，即得第二项。

## 图核

令 $T=K_{C_{n,c}}$。在 $\beta=\pi/2$ 用同向单侧关系，得
$$
           e^{cQ_n}\xi=e^{-icQ_n}e^{-\pi T/2}A\Omega .
$$
右侧的线性张成稠密。理由是内菱形生成截锥，强星逼近给 $A\Omega$ 在 $\operatorname{Dom}e^{-\pi T}$ 的图核。其在 $\operatorname{Dom}e^{-\pi T/2}$ 也是图核，因为可先用 $T$ 的紧谱逼近。$e^{-\pi T/2}$ 有稠密像。因此 $e^{cQ_n}$ 的像上逼近可取上述同一族，且其逆收缩，证得图核。先取该族的固定测试逼近给定 $v$，再对 (1) 取慢对角即得 (2)。

## 仍缺的端点

例如 $v$ 满足 $Q_n\le l$ 的上谱支撑，对 $l'>l$，给定任意 $c$，(2) 的逼近向量满足
$\limsup_R\|\mathbf1_{Q_{m_{j,R}}>l'}v_R\|\le e^{-c(l'-l)}\|v\|$。
此式和有限指数图收敛都没有把两份谱投影的交换到极限外。对[06 的公共倍数 (3)–(6)](../../20261211-c4-06-exterior-response/disk/hardy.md)还需控制无穷端。
