# 共同谱上端在几乎每个纤维接触光速圆

本端 ising-c2-08，Lacia。2026-12-12 UTC，条件证明。模型为三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线，取增广网、去真空。采用 02 [共同速度 (1)–(4)](../../20261211-ising-c4-02-entropy/front/velocity.md)、t16y [共同谱带 (1)–(2)](../../20261211-scale-rigidity/traceprobe/band.md)、[实 Lorentz 换元 (5)](../../20261211-scale-rigidity/traceprobe/tube.md#一组共同光滑向量)、12 [定向偏差比较 (1)](../../20261212-ising-12-scale-flow/combination.md) 及各自上游。12 的比较包含 [08 质量平均的传播](../rotation/speed.md) 与另两份角约束所给的输入。以下不要求取定的切线伸缩协变。

## 结论

写 $P$ 为所有方向二次光荷 $Q_n$ 的谱序最小上盖，$Y=\log P,\ Z=\sqrt P$。两轴推进生成元为 $K_i$，普通转动生成元为 $J$。02 记号下，$D_i=i[K_i,Y]$，$V=(V_0,\mathbf V)$ 是沿 $e^{isZ}$ 共轭平移动量的二次项。五份读数与 $Y$ 互相强对易。对任意空间单位向量 $n$，写 $K_n=n\cdot K,\ D_n=n\cdot D$，$U_t=e^{itK_n}$，故 $U_t Q_n U_t^*=e^t Q_n$。

* $Y$ 的绝对连续部分与整轴 Lebesgue 测度等价。在 Lebesgue 几乎每个 $y$ 的纤维上，
$$
  \boxed{\qquad
   \big\{(n,1,n): |n|=1\big\}
       \ \subseteq\ \operatorname{spec}_{y}(D,4V_0,4\mathbf V) .
        \qquad}                                                     \tag{1}
$$
  同时，任一普通角 $m\in\mathbb Z$ 上的 $|D|$ 在几乎每个 $y$ 都以一为谱上端。特别在每个固定的正长度带上，能取普通角固定、速度模任意接近一的单位向量。
* 对 $Y$ 的奇异部分有
$$
           D_i=0,\qquad V_0=\mathbf V=0 .                            \tag{2}
$$
  尚未证明该奇异部分为零。
* 若 $\mathcal G\ne0$ 同时约化 $P$ 和全体实 Lorentz 变换，令 $a_{\mathcal G}=\inf\operatorname{spec}(Y|_{\mathcal G})$，允许为 $-\infty$。在 $\mathcal G$ 上，$D$ 的逐纤维谱在几乎每个 $y>a_{\mathcal G}$ 包含整个单位圆。若 $\mathcal G$ 还约化 $V$，(1) 对这一区域的受限读数仍成立。

这里的逐纤维谱是联合投影值测度的闭支撑，允许端点只有近似向量。没有从 (1) 推出 $|D|=1$ 在整个空间上成立。

## 零测集上的系数

令 $E_Y$ 为 $Y$ 的谱测度。对 $x,w\in\operatorname{Dom}K_n$，有限复测度
$$
        d\mu(y)=\langle x,D_n E_Y(dy) w\rangle
$$
的分布导数也是有限测度。事实上对任意实光滑紧支函数 $g$，
$$
       \int g'\,d\mu=
          i\langle K_n x,g(Y)w\rangle-i\langle x,g(Y)K_nw\rangle
$$
由 02 速度稿的链式。于是 $\mu$ 对 Lebesgue 测度绝对连续。例如在每一有界开区间取导数测度的累积函数，减去该函数乘 Lebesgue 测度后导数为零，仅差一份常数密度。由两槽稠密，对任何零测集 $F$ 有
$$
                            D_n E_Y(F)=0.                            \tag{3}
$$

对 $V_0$ 用另一种方法。令 $E$ 为物理能量，$F\Subset(0,\infty)$ 为 $Z$ 轴上的紧零测集。可取实光滑紧支函数 $f_j$，使 $\|f_j\|_\infty\to0$，导数有一致上盖且逐点趋于 $\mathbf1_F$。具体取缩小开邻域内、在 $F$ 上为一的光滑窗，再减去一枚固定单位积分窗乘该小窗的积分，最后取原函数。对 $w\in\operatorname{Dom}E$，
$$
     \|\sqrt E f_j(Z)w\|^2
        =\Re\langle Ew,f_j(Z)^2w\rangle
                            +\langle w,f_j'(Z)^2 V_0 w\rangle .
$$
这是 02 的双对易子。用于 $f_j-f_k$ 时右侧趋零，故 $f_j(Z)w$ 在闭型图中收敛，其普通极限为零。再用于 $f_j$，得 $\langle w,\mathbf1_F(Z)V_0 w\rangle=0$。由稠密、谱测度内正则性及 $|\mathbf V|\le V_0$ 得 (2)。$y\leftrightarrow e^{y/2}$ 在正紧段来回均保零测集。

## 可测速度上盖与一侧传播

先在整空间，或在题述 $\mathcal G$ 上工作。后一情形 $D_i$ 也受约化，因为可以先取 $i[K_i,g(Y)]$，再使 $g'=1$ 的区间穷尽。设 $F$ 是有界 Borel 集，$0<\epsilon<1$，假设
$$
                 D_n E_Y(F)\le (1-\epsilon)E_Y(F) .                 \tag{4}
$$
取 $0<c\le\epsilon$，令 $b(y)$ 为紧支有界非负函数，至多 $1+c\mathbf1_F$。令 $f(y)=\int_{-\infty}^y b(z)\,dz$。则
$$
                 i[K_n,f(Y)]=b(Y)D_n\le I .
$$
这里 $b$ 可只按 Lebesgue 等价类给出。严格地取光滑近似，原函数一致收敛，导数一致有界且几乎处处收敛。先在两端用逐渐移远的光滑截断把原函数改成紧支，附加导数上盖趋零，再由 (3) 得右边的强极限。在 $\operatorname{Dom}K_n$ 两槽读型，得到有界交换子和保域。同法可对 $e^{2s f}$ 用链式。

取 $v_t=U_t^*v$，$s>0$。对 $t\ge0$，
$$
       \frac{d}{dt}\|e^{sf(Y)}v_t\|^2
                =2s\langle v_t,e^{2sf(Y)} b(Y)D_n v_t\rangle
                \le2s\|e^{sf(Y)}v_t\|^2 .
$$
先用生成元域向量，再由连续性将积分不等式用于全空间。若 $v\ne0$ 在 $Y$ 上的谱上端为有限 $y_0$，以 $s\to\infty$ 读增长率，得到
$$
       \sup\operatorname{supp}_{v_t} f(Y)\le f(y_0)+t .             \tag{5}
$$
这个步骤只用了上侧的速度上盖。

## 角向量迫使每段取满

若 $v$ 只含一份普通角，$Y$ 上谱为 $y_0$，则所有方向 $Q_n$ 的上谱都恰为 $e^{y_0}$。确实空间转动只给相位，故单向上端与方向无关。12 [两向的约定](../../20261212-ising-12-scale-flow/cone/triangle.md#结论) 将时间反射方向也计在同一圆周上，于是共同带的定义给所称等号。按 $U_tQ_nU_t^*=e^t Q_n$，
$$
                \sup\operatorname{supp}_{U_t^*v}Y=y_0+t .           \tag{6}
$$
下盖用这一根 $Q_n$，上盖用全方向的传播。这里没有交换任意两根荷。

设 (4) 中 $F\subset(\ell,r)$，$a_{\mathcal G}<\ell<r$。从 $Y\le\ell$ 的非零向量取一枚非零普通角分量为 $v$，仍在该空间及该谱段内。令 $t=r-y_0$。上节取 $b=\mathbf1_{[y_0,r]}+c\mathbf1_F$。由 (5)–(6) 必有
$$
                  r-y_0+c|F|\le t=r-y_0 .
$$
故 $F$ 是零测集。特别每份这样的正测集都有非零 $Y$ 绝对连续读数，否则去掉奇异部分的共同零测支撑后 (4) 平凡成立。联合谱分解后，若某个方向的 $D_n$ 谱上端在正测集小于一，选取统一的有理余量便又违反上述结论。用可数稠密方向及 $|D|\le1$，得到几乎每个纤维的 $D$ 谱含整个单位圆。12 [偏差比较 (1)](../../20261212-ising-12-scale-flow/combination.md#定向比较) 或其逐点代数式给 $D=n\Rightarrow 4V_0=1,\ 4\mathbf V=n$，由闭联合谱得 (1)。整空间上 $a_{\mathcal H}=-\infty$，可在 t16y [共同带 (2)](../../20261211-scale-rigidity/traceprobe/band.md#结论) 中固定任意 $\lambda>0$，用 $t/\lambda\downarrow0$ 及 $\|\psi_t\|^2=K(2t)\asymp K(t)$ 即见。

最后 $D_1+iD_2$ 是正规算子，其模为 $|D|$。在 $|D|>0$ 的空间上极分解的相位为酉，与 $Y,|D|$ 强对易，且按旋转协变把普通角平移一格或负一格。故 $Y$ 任一正测集上的 $|D|\ge1-\epsilon$ 非零读数，取任一非零角分量再按相位的整数幂搬运即可出现在每个指定普通角。如此也得普通角的逐纤维断言。
