# 周期高度与任意通量密度的非线性对偶

**条件证明，ising-c4-05。** 依赖[有号高度二阶展开 (1)–(7)](../audit/variation.md)、[周期值 (1)–(2)](period.md)、[指数截深 (2)](tail.md)和[实延拓](floor.md)。结果作用在一条实际磁场切线 $Z$ 上，不要求伸缩协变。

设 $P\to\infty$ 是单胞粗格边长，$a=a_P\ge1$ 为任意整数。以 $R=aP$ 为细格物理单位，假定沿该列取得磁场切线 $Z$。记 $c_P$ 为[周期稿](period.md)的 $c_{P,a}$ 向上容量，已按 $a^3$ 除回。令 $\mathbb T^2=[0,1)^2$，将 $p\in L^1(\mathbb T^2)$ 按格胞平均
$$
         p^P_i=P^2\int_{(i+[0,1)^2)/P}p(x)\,dx,
        \qquad p\ge0,\qquad\int_{\mathbb T^2}p=c_0.
$$
则对所有这些密度及连续实图 $v$，均有极限
$$
 \begin{split}
 \mathcal C_Z(v)&=\lim_{P\to\infty}P^{-3}c_P(\lfloor P v(i/P)\rfloor),\\
 \mathcal C_Z^*(p)&=\lim_{P\to\infty}P^{-3}c_P^*(p^P)
        =\sup_{v\in C^\infty(\mathbb T^2)}
                  \left[\int_{\mathbb T^2}pv-\mathcal C_Z(v)\right].
 \end{split}                                                        \tag{1}
$$
右端只依赖 $Z$。注意 (1) 的对偶输入是密度，没有宣称对弱收敛到奇异测度的任意离散通量也成立。

近均匀压力的二阶项、最优图的极限以及核识别见[周期共轭式 (2)、(3)、(7)](../obstacle/dual.md)。下文不使用压力接近均匀的假设。

## 周期极限

由单调和共同平移，$P^{-3}c_P$ 关于 $P^{-1}$ 倍高度的上确界范数有 Lipschitz 常数 $c_0$。所以只须先取固定光滑 $v$，还可同时加常数使 $v\le0$，有界格数的舍入误差趋零。将此图重复 $N\times N$ 份，方片之外置零。由[周期稿 (1)](period.md)，按 $N^2P^3$ 除回后，和原周期值相差至多 $C_v\log(2+N)/N$。再把最外一圈逐渐截到零，选固定的光滑截断使乘积为紧支光滑图。所改条带可由 $O(N)$ 个宽高 $O_v(R)$ 的半盒覆盖。以全图最低处作基面，按次模及[单盒上盖 (3)](../hull.md)，归一后再付 $C_v/N$。细格放大图与连续函数在每个细格点的高度相差 $O_v(a)$。在固定 $N$ 下可由[有号高度稿 (1)](../audit/variation.md)中一致逼近的结论替代。于是先送 $P\to\infty$ 再送 $N\to\infty$ 得 (1) 首式。此论证不要求切线的任意周期化先已给定。

对偶下盖在整点共轭直接代入任一固定光滑 $v$ 即得。反向，取 $\max g=0$ 的近最优整图并截深至 $-KP$，固定 $K\ge1$。由[指数截深](tail.md)，至多损失 $Ce^{-cK}P^3$。在单位环面令 $u_P$ 是 $g/P$ 的阶梯图，取固定光滑非负近似恒等核 $\rho_\epsilon$，$v_P=\rho_\epsilon*u_P$。在 $i/P$ 采样的 $P v_P$ 向量是 $g$ 的若干周期格平移的凸平均，权重由卷积对各格胞积分给出。按[实延拓](floor.md)及平移不变，延拓后的容量只降不升。延拓在上确界范数下仍为 $c_0P^2$-Lipschitz，所以归一后下整至多损失 $c_0/P$。线性项的归一误差至多
$$
         K\|p-\check\rho_\epsilon*p\|_1+o_P(1),\qquad
                     \check\rho_\epsilon(x)=\rho_\epsilon(-x).
$$
确实 $\int p u_P$ 恰为原线性项，$\int p v_P$ 与采样线性项之差由 $v_P$ 的固定梯度上盖控制。对固定 $K,\epsilon$，$v_P$ 在每个 $C^k$ 范数有一致界，可抽光滑极限，再用首式。先让 $\epsilon\downarrow0$，再让 $K\to\infty$，证明 (1)。

## 反向恢复和误差

对同样总质量的两个非负密度，记 $u=\|p-p'\|_1\in(0,1/2]$。有
$$
 |\mathcal C_Z^*(p)-\mathcal C_Z^*(p')|
                              \le C u(1+\log(1/u)).                 \tag{2}
$$
事实上归一图截在 $[-KP,0]$ 后，改变离散线性项按 $P^3$ 除回至多付 $Ku$，另加上面的指数截深误差。取 $K$ 为充分大常数乘 $1+\log(1/u)$ 即可。故强 $L^1$ 逼近的格胞通量与其极限有相同的共轭极限。

每个连续实图还有
$$
      \mathcal C_Z(v)=
           \sup_{\substack{p\in C^\infty(\mathbb T^2),\ p>0\\ \int p=c_0}}
                        \left[\int pv-\mathcal C_Z^*(p)\right].      \tag{3}
$$
为证缺少的方向，在近似 $v$ 的整图处选择[扫层支撑向量](dual.md) $\mu^P$，将 $P^{-2}\sum_i\mu_i^P\delta_{i/P}$ 抽到弱极限 $\mu$。质量为 $c_0$，且对每个连续 $w$ 有
$$
       \mathcal C_Z(w)-\mathcal C_Z(v)\ge\int(w-v)\,d\mu .
$$
对 $\mu$ 作光滑卷积 $p_\epsilon$。对任一光滑 $w$，把上式用于它的所有水平平移并积分，因 $\mathcal C_Z$ 水平平移不变，得
$\int w p_\epsilon-\mathcal C_Z(w)\le\int v\,d\mu-\mathcal C_Z(v)$。再令 $p_\epsilon$ 混入比例 $\epsilon$ 的常数密度 $c_0$，共轭仍不超过该上盖，因为 $\mathcal C_Z^*(c_0)=0$ 且共轭凸。以此严格正密度测试 (3) 并令 $\epsilon\to0$ 即可。

因此，若两条切线对所有光滑正通量的周期共轭值相同，就有所有连续周期高度的单胞值相同。若还对任意物理周期有此比较，可令周期趋于无穷，得到每个固定紧支光滑高度的容量相同。最后一步只需[周期稿](period.md)末段的稀疏重复界。对有号图，先把两份支撑内的变化拆成有序的正负两步，再在共同最低底面上用[柱并 (4)](../hull.md)的混差上盖，同样付 $O_v(T^{-3})$，其中 $T$ 是物理周期。这里没有从连续图上的同值直接推断体场律相同。
