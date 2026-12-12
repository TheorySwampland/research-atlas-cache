# 从标量四点数据到应力上界

**条件结果**　对下面的整块标量数据区间，三阶交叉导数给出 $c=C_T/C_{T,s}<239/250$。符号证明包括任意高自旋和任意高后代，不要求应力三点系数或输入 $c$ 的估计。结合长程能量维数的一个略加强假设，可只用标量数据、谱隙及插值条件判定 Ising 特例。未证明实际 Ising 满足所有输入。

## 短程假设

令 $\sigma$ 是三维酉 CFT 中的单位归一实标量。记 $x=\Delta_\sigma$，$e=\Delta_\epsilon$，$\lambda=|\lambda_{\sigma\sigma\epsilon}|$。本节的 $x$ 是短程维数，即 [ising.md](ising.md) 的 $\delta$。假设标准径向 OPE、交叉对称及以下数据。

* $0.51814\le x\le0.51816$，$1.41260\le e\le1.41265$，$\lambda\le1.0519$。$\sigma\times\sigma$ 的标量初级态除恒等和 $\epsilon$ 外均有 $\Delta\ge3.82$。
* 在这一 OPE 中，除总应力 $T$ 外的自旋二初级态满足 $\Delta\ge4.5$。特别地不允许另一个有非零系数的守恒自旋二。其余非零自旋只用酉界。

这些区间有 [Chang 等 2411.15300v2](https://arxiv.org/abs/2411.15300v2) 的数值数据和 [Henriksson 2201.09520v4](https://arxiv.org/abs/2201.09520v4) 汇集的次低态估计作参考。后者列有约 $3.82951$ 和 $5.50915$ 的次低标量及自旋二维数。所需区间的真值和谱隙仍是外部假设，不能视为已经取得的严格证书。

## 正系数与泛函

取 $\rho(z)=z/(1+\sqrt{1-z})^2$，$r=\sqrt{\rho\bar\rho}$，$u=(\rho+\bar\rho)/(2r)$。按 [Hogervorst–Rychkov 1303.1111v2 §3](https://arxiv.org/abs/1303.1111v2) 的对称径向展开，单位首项为 $r^\Delta P_\ell(u)$ 的块写为

$$
g_{\Delta,\ell}=\sum_{n\ge0}\sum_j B_{n,j} r^{\Delta+2n}P_j(u),\quad
B_{0,j}=\delta_{j\ell},\quad B_{n,j}\ge0.
$$

这里 $P_j(1)=1$，$n$ 是该文层数的一半，$j$ 为非负偶数，$j\le\ell+2n$。正性来自相同标量两端矩阵元的模方。对称构型只含偶层。取普通约化四点函数 $\mathcal G$，交叉为 $(z\bar z)^{-x}\mathcal G(z,\bar z)=((1-z)(1-\bar z))^{-x}\mathcal G(1-z,1-\bar z)$。前三个指定块在 $\mathcal G$ 中依次是

$$
1,\qquad 4^e\lambda^2 g_{e,0},\qquad 4^3\frac{x^2}{c}g_{3,2}.
\tag{1}
$$

最后一项由平移应力 Ward 归一确定。以单位无迹对称张量投影为二点范数，OPE 系数平方为 $(3x/2)^2/[(4\pi)^2 C_T]$。两个方向的无迹张量收缩给 $(2/3)P_2$，相乘正是 $x^2/c$。若另有参与 OPE 的守恒应力，此处只能读出它们的合计贡献。

令 $z(v)=(1+e^{-\sqrt2 v})^{-1}$，对两个交叉变量分别用 $z(t+w),z(t-w)$。记 $A=\sqrt2 x$，$b=\sqrt2/4$。则

$$
e^{-At}\mathcal G(z(t+w),z(t-w))
$$

关于 $t$ 偶对称。取 $q=743/100$，$a=183/200$，对上式施以 $q\partial_t-\partial_t^3+a\partial_t\partial_w^2$ 并在原点取值，得到零。令 $r_*=3-2\sqrt2$，$E=\Delta+2n$，$k=E-A$，$J=j(j+1)$。每个径向单项式连同外因子贡献 $r_*^E Q(E,j)$，其中

$$
Q(E,j)=k\left[q-k^2+(3-a)bE+\frac a2 J\right]+(1-a)E/8-a b J.
\tag{2}
$$

事实上 $\log\rho(z(v))=-2\operatorname{arcsinh}(e^{-v/\sqrt2})$，其在零的前三阶导数为 $1,-b,-1/8$，又 $P_j'(1)=J/2$。纯三阶导数给 $k^3-3bEk-E/8$，混合导数给 $k(-bE+J/2)-E/8-bJ$。交叉点位于径向收敛域内部，单项式上的多项式增长可用略大的半径吸收，故可逐项求导。

## 未指定谱全部非正

以下所有小数端点均表示准确有理数。因 $A<0.734$、$(3-a)b<0.738$，对 $E\ge3.82$，$j\le E-1$，

$$
\partial_E Q\le q-3(E-0.734)^2+1.476 E
+\frac a2 E(E-1)+\frac{1-a}{8}<0.
$$

右端在左端点已为负并递减。$Q$ 关于 $J$ 递增。对 $E\ge6$ 直接有

$$
Q/k\le q-(E-0.734)^2+0.738E+\tfrac a2 E(E-1)+0.016<0.
$$

对 $j=0,2,4$，分别代入 $E=4,4.5,5.5$ 也得负值。因此只需对两段初级态控制可能为正的首项，保留指定的第二层，其余一律可扔掉。以下 $B_{1,j}$ 用上述文献式 (3.14)，也由下节递推直接得到。

* $\ell=0$，$3.82\le\Delta\le4$。两项系数 $B_{1,0}=\Delta/(6\Delta-3)\ge4/21$，$B_{1,2}=4\Delta/[3(\Delta+1)]\ge1.056$。令 $d=3.82$，块贡献除去 $r_*^\Delta$ 后至多为
    $$
    Q(d,0)+r_*^2[(4/21)Q(d+2,0)+1.056Q(d+2,2)]<0.
    $$
* $\ell=4$，$5\le\Delta\le5.5$。有 $B_{1,4}=(79\Delta-80)/[154(\Delta-1/2)]\ge5/11$，$B_{1,6}=20(\Delta+4)/[33(\Delta+5)]\ge6/11$。略去 $j=2$ 的非正贡献，所得上界是
    $$
    Q(5,4)+r_*^2[(5/11)Q(7,4)+(6/11)Q(7,6)]<0.
    $$

以上两式右边只涉及 $x$ 和 $\sqrt2$ 的有理运算。自旋二的次低态由 $4.5$ 的条件处理，其更高层和 $\ell\ge6$ 的所有项已在统一负区。这样没有把长尾的正负留给截断误差。

## 已指定块的有理核对

给出 [ward.py](ward.py) 所用递推以便直接复算。记 $P^{(n)}=\sum B_{n,j}P_j$，$\mathrm T_m,\mathrm U_m$ 是两种 Chebyshev 多项式。对 $m>0$ 定义

$$
\mathcal B_m(E)P=4E\mathrm T_{2m}P+2EP+4\mathrm U_{2m-1}(u)(u^2-1)P'(u).
$$

将二次 Casimir 方程在 $\rho,\bar\rho$ 中按半径展开，零阶本征值 $C(E,j)=E(E-3)+j(j+1)$，正阶项移到右侧即得

$$
B_{n,j}=
\frac{[P_j]\sum_{i<n}\mathcal B_{n-i}(\Delta+2i)P^{(i)}}
{C(\Delta+2n,j)-C(\Delta,\ell)} .
$$

为核对正阶算子，令 $\Theta=\rho\partial_\rho$。在标准二次 Casimir 微分算子乘二的约定下，移到右侧的正阶部分为 $4\sum_{m\ge1}(\rho^{2m}\Theta+\bar\rho^{2m}\bar\Theta)+2\sum_{m\ge1}(\rho\bar\rho)^m(\Theta+\bar\Theta)$。在 $\rho=re^v,\ \bar\rho=re^{-v}$ 下，$u=\cosh v$，$\cosh(2mv)=\mathrm T_{2m}(u)$，$\sinh(2mv)=\sinh v\,\mathrm U_{2m-1}(u)$，故作用结果正如上式。脚本用 $uP_j=[(j+1)P_{j+1}+jP_{j-1}]/(2j+1)$ 和 $(u^2-1)P'_j=j(uP_j-P_{j-1})$ 运算。对 $\epsilon,T$ 所保留各层分母均严格为正。

定义 $S_{\Delta,\ell}=\sum_{n=0}^4 r_*^{2n}\sum_j B_{n,j}Q(\Delta+2n,j)$。其余项均非正。用 $1.41421356237309<\sqrt2<1.41421356237310$ 和 $(4r_*)^e<0.58756$ 作有理区间运算，后一个不等式取 $e=7063/5000$ 的最坏端点后升至 $5000$ 次方即可检查。得到

$$
\begin{aligned}
5.78445&<S_{e,0}<5.78529,\qquad
14.20526<S_{3,2}<14.20580,\\
Q(0,0)+1.0519^2\cdot0.58756\, S_{e,0}&<-1.28973,\qquad
(4r_*)^3 x^2 S_{3,2}<1.23288.
\end{aligned}
$$

综合交叉与正性，$0<-1.28973+1.23288/c$。应力 Ward 系数要求 $c>0$。因此

$$
\boxed{c<\frac{1.23288}{1.28973}<\frac{239}{250}.}
\tag{3}
$$

代码仅复算有限有理不等式，不含优化器、截断后猜测的符号或浮点输入。运行命令为 `uv run --no-project python ward.py`。

## 接合长程分支

现在以 $x$ 表示沿长程分支的维数。采用 [ising.md](ising.md) 式 (12)–(20) 的条件，但将 (12) 略加强为

$$
2x\le a_x=\Delta_\epsilon(x)\le\frac32-\frac14\left(\frac34-x\right),
\qquad \frac{27}{50}\le x<\frac34 .
\tag{4}
$$

可用 [odd.md](odd.md) 的体内条件给出所需的两个矩关系。此处采用原始奇谱阈值 $E\ge a_x+3-x$，没有再同时使用放宽的 $1/2000$。

在 [ising.md](ising.md) 的记号中，$t=x-1/2$，$y=5/2-t$，$D=7(1/4-t)/4$ 为 $d=a_x-2x$ 的新上界。其单调性论证仍适用。在 $d=D$ 有 $u=15/16-3t/4$，$v=17/16-5t/4$，$z=2-u$。有

$$
\frac{r(v)}{r(u)}\le\frac76,\qquad
\frac{(1-2t/3)(1-t)}{(1+2t)^2}\frac{r(z)}{r(u)}\le\frac76.
$$

确切地，清分母后分别检查

$$
7u(y^2-v^2)-6v(y^2-u^2),\qquad
7(1+2t)^2u(y^2-z^2)-6(1-t)(1-2t/3)z(y^2-u^2).
$$

均为正。写成 $\sum_j c_j(t-1/25)^j$ 后，$c_0>0$ 且 $c_1+\sum_{j\ge2}\min(0,c_j)(21/100)^{j-1}>0$，见脚本最后两项多项式检验。于是 $b(1-R)\le 7\pi^2 D^2(1+D)^2/576$。在低端照旧丢去非负贡献，令 $t_0=1/25$，$D_0=147/400$，积分得到

$$
\begin{aligned}
F_s-F_{\rm SR}
&\le\pi^2\left[\frac{t_0^2}{16}-\frac{t_0^3}{8}
+\frac1{144}\left(\frac{D_0^3}{3}+\frac{D_0^4}{2}+\frac{D_0^5}{5}\right)\right]\\
&<\frac{27708472527483}{10035200000000000}
<\frac{11}{250}\frac{63}{1000}<\frac{11}{250}F_s .
\end{aligned}
$$

故对满足两组输入的短程端点，$F_{\rm SR}>(239/250)F_s>k_s C_T$。这个版本的假设里既没有短程 $F$ 也没有短程 $C_T$ 的数值。仍需证明标量数据区间、谱条件、分支存在和球面匹配。若只知道一份理论含有这样的因子，则只能处理该因子的净贡献。
