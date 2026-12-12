# 实时单磁点的截锥模中点与临界热极限

本端 ising-03，Lacia。2026-12-12 UTC。采用[实热窗 (1)–(5)](window.md)、[临界热波](thermal.md)、[单热判据](criterion.md)、[截锥实空间的换元](mirror.md#负实轴边值)及各自候选条件。固定题定模型的一枚实际磁切线 $X$，全篇使用同一内菱形增广网。与[未来锥分数矩](../support/cone.md)的内角条件相比，此处将实时间点以紧窗逼近，再取模群的半条带值。正实轴读数保留全部的外部变量。$K_X$ 专指轴二点，$K_X(1)=1$。

## 单点与结论

取 $4ab=M^2+k^2$，$H=M^2$，$Y=i\partial_k$，$Q=b(Y^2+\kappa)$，$\kappa=\Lambda^2$。令 $W=\{u<0<v\}$，$C_T=V_+\cap\{u<T\}$。虚时间点波为 $\Psi_{R,X}=X(iR e_0)\Omega$。取实时间内光滑紧支的非负近似单位 $f_\epsilon$，积分一，支撑缩至实点 $e_0$，写 $x_\epsilon=X(f_\epsilon)\Omega$。$T>1$ 时用 $\Delta_T,J_T$ 表对应截锥的模算子与模共轭。整锥的 $\Delta_+,J_+$ 只在标准部分 $E$ 上取。则
$$
 \boxed{\begin{aligned}
    Z_X(R)
      &:=\|e^{R Q/(1+R^2)}\Psi_{R,X}\|^2\\
      &=\lim_{\epsilon\downarrow0}\|\Delta_{1+R^2}^{1/4} x_\epsilon\|^2
       =\lim_{\epsilon\downarrow0}\langle x_\epsilon,J_{1+R^2}x_\epsilon\rangle,
                       &&R>0,\\
    Z_X(R)&\searrow Z_X(\infty)
          =\lim_{\epsilon\downarrow0}\|\Delta_+^{1/4} E x_\epsilon\|^2\\
          &=\lim_{\epsilon\downarrow0}
                         \langle E x_\epsilon,J_+ E x_\epsilon\rangle
            =\pi\int_0^\infty e^{-2m}d\nu_X(m).
 \end{aligned}}                                                     \tag{1}
$$
$\nu_X$ 为实热窗稿的局部极限。两种四分之一次幂作用后的点波都在普通 Hilbert 范数有强极限。未将 $X(e_0)\Omega$ 本身当作普通向量。

采用上述候选输入，只要每枚实际切线上有
$$
  \boxed{\qquad Z_X(\infty)\ge K_X(2),\qquad}                       \tag{2}
$$
即得完整 Comparator C。等价地可要求 $Z_X(n)\ge K_X(2)$ 对每个正整数 $n$ 成立。另有平移的精确对照
$$
           \|e^{(R-1/R)a}\Psi_{R,X}\|^2=K_X(2),
$$
因虚位移两光向分量变成 $(1/R,R)$。尚未证明 (2) 的反向估计。

## 从点波到模中点

令 $s=R+1/R$，$p_R=(-R,R,0)$，顺序为 $u,v,y$。$p_R$ 属于以 $(-s,0,0)$ 为顶点、截于 $u=0$ 的未来锥 $W_s$。按截锥实空间公式，
$$
               H(W_s)=e^{iQ/s}H(W).
$$
仿射等距 $(u,v,y)\mapsto(R(u+s),v/R,y)$ 将 $p_R$ 送到 $e_0$，$W_s$ 送到 $C_{1+R^2}$，故可以在 $W_s$ 求实点极限。

对 $w\in H(W_s)$，$w'=e^{-iQ/s}w\in H(W)$。取推进 $B_0=-ib\partial_b$，$\Delta_W=e^{-2\pi B_0}$，则
$$
         \Delta_W^{1/4} w=e^{-Q/s}\Delta_W^{1/4} w',
          \qquad
         \|\Delta_{W_s}^{1/4}w\|
                      =\|e^{Q/s}\Delta_W^{1/4} w\|.
                                                                    \tag{3}
$$
确实 $e^{itB_0}w=e^{ie^t Q/s} e^{itB_0}w'$，两槽都在楔实空间中，故可向上移至 $t=i\pi/2$，中间相位在开条带为收缩。于是第一式成立，先由此知道左侧在反指数域，再得第二式。该推导对实向量之差也有效。

对 $p=(-U,V,y)$ 在 $p_R$ 的内紧小邻域，$0<U<s$ 且 $V>y^2/(s-U)$。把光滑实窗的楔推进移至中线，单磁质量波变成
$$
       e^{-bV-iky-Uk^2/(4b)}\,G_{U/(4b)},\qquad
                   G_t=J[e^{-t m^2}].
$$
可在中线之前的高度 $\theta$ 先用 $b\mapsto e^{i\theta}b$。紧窗位于 $U,V>0$，在下边通过对时空坐标分部取得共同高能迅降，在内高有虚时阻尼，故用有界推进谱片的全纯唯一性得到所写中线值。横向 Fourier 变换后再乘 $e^{Q/s}$，所得向量在 $b,Y$ 表示为
$$
       \sqrt{2b/U}\,
          e^{-bV-b(Y-y)^2/U+bY^2/s}
                         e^{b\kappa/s} G_{U/(4b)} .
                                                                    \tag{4}
$$
这是在小邻域上强连续的普通向量族。内部指数合法，因 $b/s<b/U$。其平方范数在固定 $b$ 上至多为
$C(b^{\delta_-}+b^{\delta_+})$，由实热波稿 (5) 在 $\sqrt b$ 尺度使用。横向积分给
$$
       \sqrt{\frac{2\pi b}{U}}\,(1-U/s)^{-1/2}
                               e^{-2b(V-y^2/(s-U))}
$$
乘内部范数平方。以 $db/b$ 积分有共同的可积支配，强连续性由固定 $b$ 的长度图连续性及支配收敛成立。因此用光滑窗求平均可与 $e^{Q/s}$ 交换，先在有界 $Q$ 谱上计算再取闭图即可。令窗缩至 $p_R$，(3)–(4) 给出 (1) 第一行的点波强极限。模共轭形式由实向量上的 $\Delta^{1/2}w=Jw$ 得到。

## 热积分和两个极限次序

在 (4) 取 $U=V=R,y=0$，把积分变量 $b$ 换成 $b/R$。记
$$
       T_X(t,a)=\|e^{\kappa/(4(t+a))}G_t\|^2 .
$$
则
$$
 \boxed{\quad
       Z_X(R)=\sqrt{2\pi}\sqrt{1+R^{-2}}\int_0^\infty
            b^{-1/2} e^{-2b}\,
            T_X\!\left(\frac{R^2}{4b},\frac1{4b}\right)db .
       \quad}                                                       \tag{5}
$$
按实热波稿 (6)，$T_X(t,a)$ 随 $t$ 不增，趋于 $U_X(a)=\int e^{-2a m^2}d\nu_X(m)$。固定任一正下截口支配后，(5) 在无穷端可积分取极限。代入
$$
        \int_0^\infty b^{-1/2}\exp(-2b-m^2/(2b))\,db
                          =\sqrt{\pi/2}\,e^{-2m}
$$
即得 (1) 的最后一项。该积分公式可对 $m>0$ 求导，用 $b\mapsto m^2/(4b)$ 得导数为原函数的 $-2$ 倍，再取 $m=0$ 定常数。

在同一枚固定实窗上，$T$ 增大时 $\|\Delta_T^{1/4}x_\epsilon\|$ 不增，且
$$
          \Delta_T^{1/4}x_\epsilon
                         \longrightarrow \Delta_+^{1/4} E x_\epsilon .
$$
确实第一图块 $R_T=(1+\Delta_T)^{-1}$ 强增到 $1-E+(1+\Delta_+)^{-1}E$。对平方范数用 $(R_T^{-1}-1)^{1/2}$，可按正预解序或先正则化逆再用平方根算子单调性。具体 $((R_T+\eta)^{-1}-(1+\eta)^{-1})^{1/2}$ 随 $T$ 不增且 $\eta\downarrow0$ 时按谱递增到目标。对向量强极限先把四分之一次幂截断，余项由
$\|\Delta_T^{1/2}x_\epsilon\|=\|x_\epsilon\|$ 一致控制。最后把同一单调性用于两枚实窗的差。固定一份 $T_0>1$ 的实点 Cauchy 上盖已由 (4) 得到，故对 $T\ge T_0$ 及整锥的标准投影均有这一上盖，可交换两个强极限。$E x_\epsilon$ 属于整锥标准实空间，给出模共轭的另一式。

## 单点的回归判据

把实热波稿的解析向量作如下直积分，
$$
      \mathcal W_X(z)=
        [\,b\mapsto W_{1/(4b),X}(z)\,],
                \qquad d\gamma(b)=\sqrt{2\pi}\,b^{-1/2}e^{-2b}db .
$$
它在上半平面全纯，并且
$$
       \|\mathcal W_X(i)\|^2=Z_X(\infty),\qquad
       \|\mathcal W_X(u)\|^2\le |u|^{-1} K_X(2/|u|)
                                             \quad(u\in\mathbb R\setminus0).
$$
第一式用 (5)。第二式用实热波稿 (8) 及同一 Gaussian 积分，$\nu_X$ 换回 $\rho_X$。全纯及强边界可用
$W_{a,X}(z)=e^{i\log\sqrt a\, D}W_{1,X}(z/\sqrt a)$，先在正轴由 (8) 验证，再解析延拓。实热波稿 (9) 即给上半平面的一致幂增长及所需 $b$ 积分支配。

于是 [单热判据 (3)](criterion.md#单切线严格上盖)的 Jensen 论证给
$$
       \log\frac{Z_X(\infty)}{K_X(2)}
          \ \le\ \int_\mathbb R
                   \log\frac{K_X(2e^{-h})}{K_X(2)}
                                       \frac{dh}{\pi\cosh h} .
                                                                    \tag{6}
$$
约定 $\log0=-\infty$。换元 $|u|=e^h$ 时额外的 $-h$ 按偶概率积分为零。对无整场尺度律的切线，(6) 严格。事实上直积分取等给正实轴上向量全共线和边界范数取等。对可数正有理 $u$ 同时取一份合格的 $b$，再用连续性，按[实热窗稿 (5) 后](window.md#把任意一个窗磨宽)即得固定点。

右侧按[单热判据末节](criterion.md#回归只测二点量)是连续有界函数的轨道导数，用 $x\mapsto\log K_X(2e^{-x})$ 作该节的 $F_X$ 即可。严格滑动幂和磁二点 Laplace 式给共同的一阶导数界。若存在非固定切线，按 02 端点回归稿的单边可积性，在一份非零回归测度上必有右侧非正的点，由严格性违反 (2)。故 (2) 足以排除非固定切线，余下按单热判据所列上游得到 C。

**版本与限制。** 2026-12-12 09:00 UTC 实热窗稿 SHA256 前缀 04cbb3839b0e。实热波、单热判据、反相位、未来锥分数矩的 Git blob 依次为 52391cfc96b9、5e6d5940d7c0、23ba3640a677、065748c2b0f9。未由截锥包含得到所需下界，(1) 的模矩单调性方向只给极限的上盖。
