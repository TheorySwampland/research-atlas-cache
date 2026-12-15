# 正反馈过线值与四阶缺口的双向估计

取[正反馈定标](feedback.md)的 $\Theta_c(\rho)$，$\lambda=\lambda_{\max}(D_{\sqrt\rho}G D_{\sqrt\rho})$ 是零场线性化给出的临界值。过线时的谱损失为
$$
             \delta_c=1-\Theta_c(\rho)/\lambda .
$$
它在小的**固定**水平 $c$ 就能检测标准化四阶缺口。还有相同量级的非线性稳定余量，见[Jacobian 稿](majority-stability.md)。

## 有限表的结论

保留 $\rho_i>0$ 的格站，假设零场相关 $G_{ij}$ 逐项严格正，适用于连通有限铁磁图的非空表或题定无限格的有限表。令 $M=D_{\sqrt\rho}G D_{\sqrt\rho}$，$\phi$ 为非负单位 Perron 向量，$g=1-\lambda_2(M)/\lambda>0$，单站取 $g=1$。对单位向量 $x\ge0$ 记
$$
     S_x=\sum_i \sqrt{\rho_i}\,x_i\sigma_i,\qquad
     V_x=E S_x^2,\qquad u_x=3-\frac{E S_x^4}{V_x^2}.
$$
置
$$
     A_c=\sqrt{2c/3},\qquad
     B_c=\begin{cases}(\sqrt{2c}-c)/\sqrt3,&0<c\le1/2,\\
                       1/(2\sqrt3),&c\ge1/2 .
          \end{cases}
$$
则
$$
 \boxed{\qquad
      \frac{g B_c}{g+2\sqrt2 B_c}\sqrt{u_\phi}
                \ \le\ \delta_c\ \le\ A_c\sqrt{u_\phi}.
       \qquad}                                                     \tag{1}
$$
当 $c\downarrow0$，$\delta_c=\sqrt{2c\,u_\phi/3}\,(1+O(\sqrt c/g))$。不要求 $u_\phi$ 有固定正下界，也不要求 $c$ 比 $u_\phi$ 小。若 $x_c$ 是[正反馈对偶 (2)](feedback.md#两个互为对偶的磁化单位)中的非负单位极大向量，则 $0<c\le1/2$ 时
$$
                \|x_c-\phi\|_2\le C g^{-1}\sqrt c\,u_\phi^{1/4}.
                                                                    \tag{2}
$$

## 一维读数的锐首项

对一枚非零正磁化 $S$ 写 $V=E S^2$，$u=3-E S^4/V^2$。沿[正方向 Lee–Yang 乘积](../../20261211-tangent-uniqueness/field/crossover.md)，取 $z=t^2 V/2$，有
$$
     \log E e^{tS}=\sum_j\log(1+p_j z),\qquad
      p_j>0,\quad\sum_jp_j=1,\quad\sum_jp_j^2=u/3 .
$$
这里 $S$ 是有限站读数，分布有界。有限图上由[Lee–Yang 定理](https://www.unige.ch/~velenik/smbook/Ising_Model.pdf)及正场逼近，零点全在虚轴。对无限格固定有限表后由自由耗尽与 Hurwitz 保留。生成函数为偶的指数型整函数，按相反零点成对作 Hadamard 分解，零点处的值一排除前因子。两个幂和由二、四阶 Taylor 系数给出。只在实际有限表使用这一步。

由 $\mathcal N_c$ 的定义，
$$
   1-\frac{\mathcal N_c(S)^2}V
      =\inf_{z>0}\frac{c+\sum_j[p_jz-\log(1+p_jz)]}{z}.
$$
令 $v=\sqrt{u/3}$。对 $x\ge0$，$x^2/(2(1+x))\le x-\log(1+x)\le x^2/2$，且 $p_j\le v$。改变量 $s=zv$ 后，上下界分别是 $v$ 乘 $c/s+s/2$ 和 $c/s+s/(2(1+s))$ 的下确界。后一式在 $c<1/2$ 时取 $s=\sqrt{2c}/(1-\sqrt{2c})$，否则在无穷远取下确界。即
$$
             B_c\sqrt u
       \le 1-\mathcal N_c(S)^2/V\le A_c\sqrt u .                   \tag{3}
$$

## 四次根控制方向改变

对任意四个实向量令
$$
            T(a,b,d,e)=-\kappa_4(S_a,S_b,S_d,S_e),
          \qquad D(a)=T(a,a,a,a)^{1/4}\quad(a\ge0).
$$
由 [Ding–Song–Sun 的任意实场协方差不等式](https://arxiv.org/abs/2107.09243)，固定 $d,e\ge0$，$T(\cdot,\cdot,d,e)$ 是半正定型。确实 $E_{tS_a}[S_d S_e]-E_{tS_a}S_d\,E_{tS_a}S_e$ 在 $t=0$ 取最大，二阶导数为 $-T(a,a,d,e)$，这里允许 $a$ 有号。这与[删点稿](../../20261211-critical-magnetic-path/paper/scale.tex)所用的二阶论证相同。逐项非负性来自 Lebowitz 不等式。

对 $a,b\ge0$，记 $Q_i=T(a^{4-i},b^i)$，上标表示重复槽数。对另两槽固定时用 Cauchy 得 $Q_i^2\le Q_{i-1} Q_{i+1}$，$i=1,2,3$。因此 $Q_i\le D(a)^{4-i}D(b)^i$，有零项时由非负性与这三条不等式直接成立。展开 $D(a+b)^4$ 即得三角不等式，另有
$$
       |D(a)-D(b)|\le D(|a-b|)
           \le 2^{1/4}\sqrt\lambda\,\|a-b\|_2 .                    \tag{4}
$$
最后用 $E S^4\ge (E S^2)^2$。尤其，不能只估四阶亏损本身对方向的 Lipschitz 常数，那会在小亏损处丢幂次。

[对偶式](feedback.md#两个互为对偶的磁化单位)给 $\Theta_c=\max_{x\ge0,\|x\|=1}\mathcal N_c(S_x)^2$。取 $x=\phi$，由 (3) 得 (1) 上界。反向，写 $d=\|x-\phi\|_2$，
$$
 \begin{aligned}
  1-\frac{\mathcal N_c(S_x)^2}{\lambda}
   &\ge 1-\frac{V_x}{\lambda}
                  +B_c\frac{D(x)^2}{\lambda}\\
   &\ge \tfrac12 g d^2
              + B_c (u_\phi^{1/4}-2^{1/4}d)_+^2 .
 \end{aligned}                                                     \tag{5}
$$
第一项用 $1-\langle x,\phi\rangle^2\ge d^2/2$。对 $d$ 求最小即得 (1)。对 $x=x_c$，将右边的平方下盖为 $\sqrt{u_\phi}-2^{5/4}u_\phi^{1/4}d$，配合 $A_c-B_c=c/\sqrt3$，解二次不等式得 (2)。

## 真实格点的统一谱隙

取 $\rho_i=R^{-3} f(i/R)$，$f$ 为固定非零非负光滑紧支窗。令
$$
 u_f(R)=3-\frac{E(\sum_i \rho_i\sigma_i)^4}
                   {(E(\sum_i \rho_i\sigma_i)^2)^2},\qquad
 \delta_c(R,f)=1-\frac{\Theta_c(\rho)}{\lambda}.
$$
用[两端投票稿 (4)](majority.md#估计与取整)的候选二点比较。对充分大的全部实半径有
$$
 \boxed{\quad
  g\ge g_f>0,\qquad c_f\sqrt{\rho_i}\le\phi_i\le C_f\sqrt{\rho_i},
       \qquad  u_\phi\asymp_f u_f(R).
  \quad}                                                          \tag{6}
$$

具体地，$q_R=G(\lfloor R\rfloor e_1)$，正平台和行和给 $\lambda\asymp_f q_R$。置 $z_i=\phi_i/\sqrt{\rho_i}$，$\sum_i\rho_i z_i^2=1$。Perron 方程为 $z_i=\lambda^{-1}\sum_k G(i-k)\rho_k z_k$。在支撑内，$G(i-k)/\lambda$ 有统一正下界，并有上盖
$$
                 A(i-k)= C_f\left(\frac{R}{1+|i-k|}\right)^p
                     \mathbf1_{\{|i-k|\le C_f R\}},\qquad p<2 .
$$
在质量元 $R^{-3}$ 的格上 $\|A\|_{3/2}\le C_f$，因 $3p/2<3$。迭代三次，用 $\rho_i\le C_f R^{-3}$ 及 Young 卷积不等式 $\|A*A*A\|_\infty\le\|A\|_{3/2}^3$，得到 $z_i\le C_f \sum_k \rho_k z_k\le C'_f$。由单位二范数，$\sum \rho_k z_k\ge 1/C'_f$，故 $z_i$ 亦有正下界。于是 $M_{ik}\ge a_f\lambda\phi_i\phi_k$，可取 $0<a_f<1$。减去此秩一矩阵后余阵逐项非负，以 $\phi$ 为特征值 $(1-a_f)\lambda$ 的正向量，证明谱隙下盖。最后 $S_\phi$ 的原自旋权正是 $\rho_i z_i$，按二点和负四阶累积量逐项非负分别比较，得 (6)。

结合 (1) 与 (6)，对每个 $0<c\le1$ 有
$$
                \delta_c(R,f)\asymp_f\sqrt{c\,u_f(R)} .             \tag{7}
$$
比较常数可与 $c,R$ 同时无关。对任意更高的固定水平也有 $\delta_c\asymp_{c,f}\sqrt{u_f(R)}$。所以某一固定水平处的一致严格隙与该窗统一的标准化四阶亏损完全等价。若再用[全尺度反泡比](../../20261211-tangent-uniqueness/higher/bootstrap.md)及[反泡四阶下盖](../../20261211-critical-magnetic-path/paper/field.tex)，则真实格点对每一固定 $c,f$ 都有一致严格隙。此最后一句保留这两份输入的全部候选前提。


## 从正反馈读回尺度下降

对固定的 $0<c\le1$，由[原格平方和 (1)–(3)](majority-budget.md)及其逐点 Yukawa 候选输入，对 $T=2^m t$ 得
$$
 \boxed{\qquad
       \sum_{j=0}^{m-1}\frac{\delta_c(2^j t,f)^4}{c^2}
       \ \le\ C_f\left[1+\log_+\frac{t q_t}{T q_T}\right].
       \qquad}                                                     \tag{8}
$$
常数不依赖水平。每档还可分别选不同的 $0<c_j\le1$，并在该档分母、分子同时换成 $c_j$。若使用反泡下盖，则还有相反方向的总量下盖
$$
       \sum_{j=0}^{m-1}\frac{\delta_{c_j}(2^j t,f)^4}{c_j^2}
        \ge \frac{c'_f}{m}\log^2(\mathcal B_T/\mathcal B_t).
$$
这里 $\mathcal B_t$ 为原格平方泡，使用 $\log(\mathcal B_{2t}/\mathcal B_t)\lesssim_f u_f(t)$。如只取[无格点误差率版本](majority-budget.md#不取格点误差率的版本)的输入，则 (8) 右端可另加 $\epsilon m$，启动半径依赖 $\epsilon$。

例如若对某个固定 $c$ 有 $\delta_c(R,f)\ge d>0$ 对充分晚的格成立，那么
$$
        q_T/q_t\ \le\ C_f (t/T)^{1+a_f d^4/c^2}
                   \qquad (T\ge t\gg_{c,d,f}1).
$$
确实从 (8) 移项并用固定倍径比较，若带 $\epsilon m$ 误差则先取 $\epsilon$ 足够小。这给出由**一次固定水平**的统一反馈隙换来的严格滑动幂。

若只沿一条实际切线有 $K(r)=r^{-1-\eta}$，则由[四窗比较 (11)](majority-barrier.md)及 (7)，在其实现列上有
$$
        \eta\ge a_f\limsup_R\frac{\delta_{c_R}(R,f)^4}{c_R^2},
                       \qquad 0<c_R\le1 .                          \tag{9}
$$
只需二点旋转性时也可用[平方和稿末节](majority-budget.md#不取格点误差率的版本)的九方向反射证明。若已知完整 C，则零场谱半径和 $\Theta_c$ 在同一单位下各自收敛，(9) 在固定水平处只读二者比的普通极限。这里没有证明整个反馈过线值随半径共同选择同一个场律。
