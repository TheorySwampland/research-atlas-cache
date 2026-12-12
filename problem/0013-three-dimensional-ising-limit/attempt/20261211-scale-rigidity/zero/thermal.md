# 处处正窗在第一枚零点上的热插入严格非零

**后续加强**　[非负系数与首根分离](strict.md)已将严格性推至任意非零非负 Schwartz 窗，包括紧支。下文保留最初的远端导数证明。

采用 t13s 的[单根和远端磁法向][simple]、[热泛函][heat]、[全尺度幂][wedge]、t13t 的[删图非负系数][delete]及本端[多盒展开](../response/addition.md)。这些前件按候选推导使用。取任意实际磁切线 $X$，按固定参考窗方差定标或乘任一固定正数。写
$$
 M(v)=E\cos X(v),\quad H(v)=\mathcal L_X(\sin X(v)),\quad
 E_{\rm th}(v)=\Lambda_X(\cos X(v)), \qquad F(v)=1/y_1(v),
$$
其中 $y_1$ 是实特征函数首个正根。以下 $v\in\mathcal S$ 非负非零，且 $F(v)=1$。$\Lambda_X$ 采用[热泛函 (1)][heat]的正定标。

**结论。** 对每一枚非负 $v$ 有 $E_{\rm th}(v)\le0$。若 $v$ 处处严格正，则
$$
                         \boxed{\, E_{\rm th}(v)<0 .\,}            \tag{1}
$$
因此 $-\Lambda_X(\cos X(tv))/M(tv)$ 在 $t=1$ 确有简单极点。对场的紧规范族和处处正的窗的紧族（仍作首根定标），严格性有统一余量。这里的极点是函数在一条正窗射线上的极点，未假设场有伸缩律。

## 先得弱符号

对有限自由图和非负站场向量 $f$，在第一枚正根之前有
$$
   \operatorname{Cov}_0(\sigma_a\sigma_b,\cos(t\sigma(f)))\le0 .
$$
事实上[逐键删除稿 (2)–(3)][delete]证明 $E_0[\sigma_a\sigma_b]-E_{itf}[\sigma_a\sigma_b]$ 的 Taylor 系数非负，分母在首根之前按 Lee–Yang 无零，且该段的特征函数严格正。于是有该式，不必假设所有排名随加键单调。先固定实际原格上的紧支源，取 $a,b$ 为任一远端短键，送自由耗尽。对 $t$ 严格小于无限体积该窗的一枚**首根**，有限图近似在整个 $[0,t]$ 最终为正，由整函数收敛。除以远端键与原点短键的正协方差再放远，得格上 $L(\cos(tX_s(f)))\le0$。同理沿取切线的列送格极限，得 $t<y_1(f)$ 时的非正性。最后取平滑截断趋于 $v$，再取 $t\uparrow1$。

为明确热泛函的尾部问题，半径 $l\ge1$ 盒上 $\|\Lambda_X\|_{(L^1)^*}\le C l^{C_0}$，由 [热秩一 (2)][rank]、热单位和滑动幂。把 Schwartz 窗按二幂半径截断，每一步的 $\cos X(v)$ 差在 $L^1$ 为任意负幂，由二阶半范数；复参数紧集及固定阶导数有同样的估计，由 Wick 及 Hölder。因而热读数及其固定阶导数可逐壳延拓，对 Schwartz 有界集一致。固定有限支撑上依赖于切线的连续性由[远端逼近 (6)][heat]给出。磁端也有同样的延拓，见[远端展开][remote]。

## 远处一枚正标

令 $\phi$ 为固定光滑非负紧支概率窗，$\phi_y=\tau_y\phi$。写 $G(y)=E[X(0)X(y)]$，$A(y)=\Lambda_X(X(0)X(y))$。则
$$
 \begin{aligned}
        D M(v)[\phi_y]&=-(H(v)+o(1))\,G(y),\\
   D E_{\rm th}(v)[\phi_y]&=-(H(v)+o(1))\,A(y).
 \end{aligned}                                                     \tag{2}
$$
特别地 $G(y)\to0$ 而 $A(y)\to\infty$。第一式是[远端展开 (1)–(2)][remote]。对紧支 $v$，第二式用[多盒稿 (2)](../response/addition.md)中两盒读数 $\sin X(v)$ 和 $X(\phi_y)$。二者均奇且均值为零，磁荷分别为 $H(v)$ 和一。注意使用的是未归一指数权的线性式，故 $M(v)=0$ 不成问题。

给出非紧支时的相对误差。令 $l=|y|^\delta$，$0<\delta<1$ 足够小，先把 $v$ 截在半宽 $l$ 之内。逐壳误差在与 $X(\phi_y)$ 相乘时最多再付 $C(l'+|y|)^{C_0}$，其中 $l'\ge l$ 为该次截断半径。Schwartz 尾给 $O_N(|y|^{-N})$ 对任意固定 $N$。对截断后两盒，应用原格多盒式时用半宽 $\lceil ls\rceil$ 而非 $s$，$s$ 是格宽分母。热误差换回 $\Lambda_X$ 的单位至多
$$
                       C l^{C_0}(|y|/l)^{-\eta},
$$
因 $1/(p_{\lceil ls\rceil}\lambda_s)\le C l^{C_0}$，两因子的原单位绝对一阶矩有界。主项精确换算为 $A(y)$ 乘两个磁读数，与选盒单位无关。先选 $\delta$ 使上式为负幂，磁荷截断误差同样可略，即得 (2)。

## 零面上的法向

由[首根法向][simple]或[相位式 (5)](phase.md)及[尾部推广](orthogonal.md)，$D M(v)[v]<0$ 且 $H(v)>0$。设 $v$ 处处正而 $E_{\rm th}(v)=0$。对任一实光滑紧支 $g$，曲线
$$
                   w(t)=\frac{v+tg}{F(v+tg)}
$$
在零附近有双侧定义，非负且首根为一。所需半径可依赖 $g$。于是已证弱符号迫使 $D E_{\rm th}(v)[w'(0)]=0$。又 $DM(v)[w'(0)]=0$，故
$$
          D E_{\rm th}(v)[g]
              =\frac{D E_{\rm th}(v)[v]}{DM(v)[v]}DM(v)[g].
$$
逐个代入 $\phi_y$，再令 $|y|\to\infty$，与 (2) 矛盾。由前述连续性及紧性得到统一版本。对于紧支窗，移动到其支撑之外的负扰动一般不可用，这个证明没有给出同样的严格性。

[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[heat]: ../../20261211-tangent-uniqueness/thermal/charge.md
[rank]: ../../20261211-tangent-uniqueness/thermal/rank.md
[wedge]: ../../20261211-tangent-uniqueness/thermal/wedge.md
[remote]: ../../20261211-ising-kac-fold/extremal/remote.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md
