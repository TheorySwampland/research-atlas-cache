# 在同一连续壁上读出一档容量

**候选条件证明，ising-05。** 采用[过渡带 (2)–(4)](terrace.md)、[压力同胚 (1)](homeomorphism.md)、[有号高度极限 (1)](../audit/variation.md)及其输入。以下极限和误差对全部实际切线一致。写 $\nu_Z^u=P_Z(u)/c_0$，这是概率测度。$S_s Z$ 表长度单位乘 $s$ 后的实际切线，等于[伸缩稿](modulus.md)的 $T_{\log s}Z$。

## 读数

取 $0\le v\le1$，Lipschitz，支撑在平面单位方片内，$\varsigma=\pm1$。用平面有号容量记
$$
     q_Z=\varsigma F_Z(\varsigma v)/c_0 .
$$
分别为正柱和负洞的非负归一读数。它对 $Z$ 连续且有界。确实对实现各条切线的格列作对角选取，固定模板的极限只依赖对角列切线。换长度单位直接给
$$
         \varsigma F_Z(\varsigma s v(\cdot/s))
                                 =c_0 s^3 q_{S_s Z}.
$$
将面积概率测度 $dx$ 也作为一种读数时，约定 $q_{\rm area}=\int v$，$S_s$ 固定这项。

给定递增凹连续模 $\omega$，$\omega(0)=0$，$\omega(t)/t\to\infty$ 于 $t\downarrow0$。令 $\mathcal E_\omega$ 为环面 Lipschitz 壁在以下范数中的闭包，
$$
       \|u\|_\omega=\|u\|_\infty+
                  \sup_{x\ne y}|u(x)-u(y)|/\omega(|x-y|).
$$
也允许 $\mathcal E=C(\mathbb T^2)$ 取一致范数。两种空间都完备，记为 $\mathcal E$。有如下局部结论。

给 $\epsilon>0$，可定一个整数 $L$，只依赖 $\epsilon,v$ 和统一常数。任取初始壁 $u\in\mathcal E$、任意邻域 $\mathcal O$ 以及有限枚连续 $0\le g_i\le1$。对所有充分小的 $s>0$，存在同一枚 Lipschitz 壁 $w\in\mathcal O$ 与 Lipschitz 函数 $0\le f\le1$，使所有 $Z$ 和面积项都满足
$$
 \boxed{\quad
 \left| L^2\int g_i f\,d\nu_Z^w-
                   q_{S_s Z}\int g_i\,d\nu_Z^w\right|
            \le\epsilon\int g_i\,d\nu_Z^w .
 \quad}                                                             \tag{1}
$$
$L$ 还可再任意增大后固定。只使用一档 $s$，无须每个模板在同一振幅可导。邻域可先缩小以保证旧的各项积分改变任意小。

## 先制备平片

略去恒零窗。所有 $\nu_Z^u$ 有全支撑，故有限枚 $\int g_i\,d\nu_Z^u$ 关于全部 $Z$ 有共同正下盖。先在 $\mathcal O$ 内选 Lipschitz 壁 $u_0$，再在边长 $d=1/N$ 的网格按格心取值，所得阶梯以光滑非负核在 $\eta d$ 内卷积，得到 $u_1$。在带外开格内 $u_1$ 恒定，带内符合[过渡带](terrace.md)的条件。若 $u_0$ 的 Lipschitz 常数为 $M$，则
$$
       \|u_1-u_0\|_\infty\le C M d,\qquad
              \operatorname{Lip}(u_1)\le C M/\eta .
$$
第二式由卷积核导数积分为零及相邻格的振幅得到。先定充分小 $\eta$，再令 $d$ 充分小，则 $u_1\in\mathcal O$。对 $\mathcal E_\omega$，只需先在距离很小时用统一 Lipschitz 界，其余距离用一致误差。

记 $V=\mathbb T^2\setminus\Gamma_{2\eta d}$，$\Gamma$ 为网格线。由[窄带界 (2)](terrace.md)，所有 $\nu_Z^{u_1}(V^c)$ 至多 $C\eta^\alpha$。由于各窗的正下盖在 $u_0$ 的固定小邻域保持，可先取 $\eta$ 使带外损失相对每个窗都任意小。闭集 $\overline V$ 周围有确定宽度的开平片，故
$$
          \nu_Z^{u_1}|_{\overline V}=A_Z(u_1,\cdot)\,dx|_{\overline V}
$$
且这些密度一致有界、等度连续，见[平片密度 (3)](terrace.md)。固定 $u_1$ 后再送 $s\downarrow0$。

## 同一档内混合振幅

取大整数 $m$，在 $V$ 内放置间距 $Ls$ 的正方网点 $a$，只保留支撑片不出 $V$ 的点。可在基本方形边上再留 $Ls$ 的缝。按第一坐标的网格指标模 $m$ 轮流使用 $k=1,\ldots,m$。写
$$
 \lambda_k=k/m,\quad
 v_a(x)=v((x-a)/s),\qquad
 f=\sum_a v_a,\qquad
 w=u_1+\varsigma s\sum_a\lambda_{k(a)}v_a .
$$
支撑不交，故 $0\le f\le1$。$w-u_1$ 一致趋零且 Lipschitz 常数有统一上盖，于是 $w\to u_1$ 于 $\mathcal E$。每点周围半宽 $Ls/3$ 只有本点的改动，且旧壁恒定。令
$$
       D_Z(t)=F_{S_s Z}(\varsigma t v)/c_0,\qquad 0\le t\le2 .
$$
$D_Z$ 凸，$D_Z(0)=0$，在 $[0,2]$ 一致有界。凸性来自周期容量凸性及紧支图的稀疏周期极限，亦可由整格实延拓的凸性再送格。为使 $0$ 端的弦斜率也一致有界，可用同一式将参数延至 $[-1,2]$。

令 $w_a(t)$ 将第 $a$ 点的振幅改为 $t$，其它振幅不变。[平片插入 (4)](terrace.md)及该式末段给
$$
    \frac{\mathcal C_Z(w_a(t))-\mathcal C_Z(w_a(0))}
                      {c_0 s^3 A_Z(u_1,a)}
                       =D_Z(t)+O(L^{-\beta}),\qquad 0\le t\le2 .
                                                                    \tag{2}
$$
所有其它点的振幅扰动同时至多 $s$。在 $t=\lambda_k$ 取左右宽 $1/m$ 的割线，支撑压力给
$$
 m(D_Z(\lambda_k)-D_Z(\lambda_{k-1}))-C m L^{-\beta}
 \le\frac{\varsigma\int v_a\,d\nu_Z^w}{s^2 A_Z(u_1,a)}
 \le m(D_Z(\lambda_{k+1})-D_Z(\lambda_k))+C m L^{-\beta}.           \tag{3}
$$
含符号的是中间项。左右各对 $k=1,\ldots,m$ 取平均后，主项分别为 $D_Z(1)$ 和 $D_Z(1+1/m)-D_Z(1/m)$，二者一致相差 $O(1/m)$。面积项也满足相应公式，取 $A=1$，$D(t)=\varsigma t\int v$。

对每类 $k$，$m L^2 s^2\sum_{a:k(a)=k}g_i(a) A_Z(u_1,a)$ 一致趋向 $\int_Vg_i\,d\nu_Z^{u_1}$，因 $V$ 是有限方片并且被积函数等度连续。先固定 $L,m,d,\eta$ 后送 $s\downarrow0$。在 (3) 上乘 $g_i(a)$ 求和，窗在单个小片的振幅趋零，因 $f\le1$，用 $g_i(x)$ 代替 $g_i(a)$ 的总误差也趋零。得到
$$
 \left|L^2\int g_i f\,d\nu_Z^w
           -q_{S_s Z}\int_V g_i\,d\nu_Z^{u_1}\right|
     \le C(m^{-1}+mL^{-\beta})\int_V g_i\,d\nu_Z^{u_1}+o(1).
$$
先定 $m$，再定 $L$，以上两项可压至任意给定正数。用过渡带损失、旧窗积分的正下盖以及 $w\to u_1$ 时压力的联合弱连续性，即得 (1)。$\eta$ 的选择可以依赖旧窗和旧壁，$L$ 无此依赖。
