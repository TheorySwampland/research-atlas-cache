# 局域零质量导数波的消去

固定[推进稿 (1)](boost.md) 的目标纤维 $Y$。记
$$
       L(f)=\widehat f(q)a\in P_{0,Y}\mathcal H_Y,\qquad a\ne0 .
$$
它只表示真空向量值分布，满足 $\Box L=0$。由 (1) 对每个实 $f$ 紧支于 $O$，
$$
               (i q_+)^m L(f)\in V_Y(O).
$$
本页证此事不可能。关键是先在无界区域取原函数，随后利用三维齐次波的支撑，避免把菱形的楔实空间交误当成局域实空间。

## 沿零半直线的原函数

令 $d=n_-/2$，于是 $q\cdot d=q_+$。如果 $O+\mathbb R_+ d\subset O$，则
$$
            L(f)\in V_Y(O) \quad
               (f\in C_c^\infty(O;\mathbb R)).                     \tag{1}
$$
取实光滑概率密度 $\rho$ 支在 $(0,1)$，$\rho_R(t)=R^{-1}\rho(t/R)$。令
$$
       g_R(x)=\int_0^R \left(\int_t^R\rho_R(v)\,dv\right)
                                          f(x-td)\,dt .
$$
这是 $O$ 中的紧支实窗，满足 $\partial_d g_R=f-\int\rho_R(t)f(\cdot-td)\,dt$。迭代 $m$ 次并乘 $(-1)^m$，所得实窗的导数波为 $(1-\widehat\rho_R(q_+))^m L(f)$。零壳上 $q_+=0$ 只是一条射线，$\mu$ 零测，故由支配收敛得 (1)。$m=0$ 直接成立。相反半直线同理。仅用连通空间旋转，$a$ 不变，可令 $d$ 是任意未来或过去零方向。

## 由截锥恢复普通局域性

沿用 c4-08 [齐次波消去][defect] 和[系数判据中从极端配对到圆盘的论证][criterion]，在这里取源 $\Theta=0$，无需应力、平均或其质量除法。现逐项说明输入。

* 对任一磁场有序多项式 $P$，取 $L$ 在最左和最右的配对差
  $$
        \langle L(\bar f),P\Omega\rangle-
                             \langle P^*\Omega,L(f)\rangle .
  $$
  这里内积第二变量线性。磁多项式真空向量是温和分布，$L$ 的范数由零壳积分给出。平移协变和前向谱给有序部分和的谱条件，极端一腿可直接用 $L(x+y)=U_Y(y)L(x)$。在该腿施加波算子后两项都是零。
* 设 $x$ 与每个 $y_i$ 都类空，并有同一未来零向量 $n$ 满足 $n\cdot x<\min_i n\cdot y_i$。在两者之间取 $s$，取 $x$ 略过去的点 $z$ 仍与每个 $y_i$ 类空。区域 $O=I^+(z)\cap\{n\cdot x'<s\}$ 包含 $x$，且对 $+n$ 半直线向内不变。每个 $y_i$ 都与此区域类空，由锥顶排除其处在区域点的未来，由零坐标次序排除过去。这些条件有共同开邻域。相反次序用过去锥与 $-n$ 半直线。故由 (1) 和局域性，上述配对差在这些构形邻域为零。对有界局域算子的有限乘积先用自伴元逼近 (1) 的向量；磁多项式与有界指数酉的互换见下面一项。
* 采用[系数判据 (5) 至“只用对楔的并得到圆盘实向量”][criterion] 的 Gevrey 核论证。其唯一能量输入是 t13v [实时间磁场能量界][energy] 的 $\nu<1$。取 $1<\sigma<1/\nu$，任意固定有限表的 Gevrey 磁窗所给的 $k$ 重积在真空上至多 $C^k(k!)^{\sigma\nu}$，逆序同界。可对有限个指数酉的乘积和其伴随同时对参数作整级数展开，先取导数将上一项传给磁多项式，Gevrey 稠密给全部测试。恢复一般类空配对后也能沿整级数传回任意此类指数酉乘积。

因此[齐次波消去命题][defect] 适用，配对差对一切 $x$ 与每个 $y_i$ 类空的构形都为零。这里三维齐次波支撑论证用的是两维空间，允许波锥内部有尾。具体地，该稿 $H$ 就是本配对差，凸多边形顶点开集上先得到有限点 Cauchy 数据，再由有序管唯一性传到全部构形。没有对正质量壳用此论证。

取 $f$ 实且支在 $Q_{s/2}$，令 $\mathcal B=\bigvee_{\overline Q_s\subset W}\mathcal W(W^{\rm opp})$。由刚所得**不同对楔内的有限乘积**配对等式，以及[系数判据][criterion] 的有界强星逼近，$L(f)$ 与 $\mathcal B_{\rm sa}\Omega$ 虚内积为零。该代数有循环分离真空，由小菱形循环及其对易端小菱形循环可知。Tomita 实空间对偶及[楔对偶 (1)、(4)][wedge] 给
$$
   L(f)\in\overline{\mathcal B'_{\rm sa}\Omega}^{\,\mathbb R}
      \ \subset V_Y(Q_{2s}).                                       \tag{2}
$$
此处 $\mathcal B'=\bigcap_{\overline Q_s\subset W}\mathcal W(W)$。这一论证使用单纤维，对所有对楔的并作代数生成。

## 低能界的矛盾

选 $Q_{1/2}$ 内实光滑概率窗 $f$，$f_s(x)=s^{-3}f(x/s)$。由 (2)，$L(f_s)$ 是局域实向量，且翻号偶、中心化。按 [screen (5)][screen]，对充分小 $s$，有 $p'>1$ 使
$$
  \|e^{-D_Y}L(f_s)\|
      \le C s^{p'}\|L(f_s)\|
      = C s^{p'-1/2}\|L(f)\| \longrightarrow 0 .
$$
另一方面，由零壳测度和支配收敛，
$$
      \|e^{-D_Y} L(f_s)\|^2
           \longrightarrow \|a\|^2
             \int_{\mathcal C_+}e^{-2q^0}\,d\mu(q)>0 .
$$
矛盾。这里实际只需低能指数严格大于 $1/2$。

[defect]: ../../20261211-ising-c4-08-even-spectrum/defect.md
[criterion]: ../../20261211-ising-c4-08-even-spectrum/criterion.md
[screen]: ../../20261211-ising-c4-08-even-spectrum/screen.md
[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
