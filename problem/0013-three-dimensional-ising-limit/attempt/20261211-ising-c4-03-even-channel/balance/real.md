# 以两份非负余项加强实轴下界

本端 ising-03，Lacia。条件稿，2026-12-12 UTC。复用本端[实轴投影导数](derivative.md)、[标量方程 (6)–(8)](cosine.md)、[换轴速度 (3)](speed.md)及其所列上游。保留投影差原函数的积分项由本端主端提出。以下不用复动量，也不假设角联络为算子。所有配对取实部。总轨道测度可无穷。

## 结论

沿用 $\delta=\|c\|^{2}$，$V=\|M N_{1}\|^{2}$，$B=\langle Z,N_{1}\rangle$，$U=U_{1}=\mathscr R(1)N_{1}$，$J_{a},L$ 为实轴导数稿的两个标量。若 $\delta>0$，则
$$
       \boxed{\qquad B>\delta/4,\qquad
                       V<\left(2-\frac{2}{9\pi^{2}}\right)B .
                  \qquad}                                           \tag{1}
$$
第二式由第一式和[余弦稿 (10)](cosine.md)立即得到。证明中主要的算子约束是 (5) 与 (11)，末节选择一枚实测试得到具体常数。该推导在候选输入下大幅加强了余弦稿 (1)，仍未消去 $B>0$。

## 两份非负项

取[实轴导数稿 (2)–(5)](derivative.md)的 $f=f_{1}=W_{1}$，含余弦列减正弦列。$Hf(R)=\int_{R}^{\infty}\mathbf1_{\Lambda\le R} f(L_{*})dL_{*}$，$G=R+H$，$\mathscr H$ 表带权 $2R\,dR$ 的全部内部空间。用长度谱坐标 $\lambda$，几乎处处 $f(R,\lambda)=0$ 于 $R<\lambda$，记
$$
 \begin{gathered}
       h(\lambda)=\int_{\lambda}^{\infty}f(R,\lambda)dR,\qquad
       j=\int_{0}^{\infty}R f(R)dR,\qquad
       \psi(\lambda)=\frac{1-(1+\lambda)e^{-\lambda}}{\lambda},
                       \qquad v_{c}=\psi c .
 \end{gathered}
$$
以上 $j$ 在普通内部空间存在，$h$ 先在正紧长度带读取。这些积分的无穷端由导数稿 (3) 后的任意 $R$ 幂上盖控制，零端对 $j$ 用 $2R\,dR$ 下的 Cauchy。零长度分量为零。则
$$
            j=U-v_{c},\qquad
        (-\lambda\partial_{\lambda}+1+\lambda)h=2(U-v_{c}).         \tag{2}
$$
第二式在正长度开轴按分布成立。为证，写 $z=Z_{1}=Z-v_{1}$，$F=\lambda z$。在 $R>\!0$，未取 $\Lambda\le R$ 投影的两列之差，在 $\Lambda>R$ 的部分正好是 $\mathbf1_{\Lambda>R}(e^{-R}Z-z)$，见[余弦稿 (3)](cosine.md)及[正弦稿 (3)](tail.md)。对 $R\,dR$，未取投影的两列全积分是 $(v_{1}-v'_{1}+v''_{1}/2)$，撇号为动量导数。这只用 $\int_{0}^{l}R\,dR=l^{2}/2$ 及输入波 $p e^{-pl}$。减去外尾即得
$$
         j=v_{1}-v'_{1}+v''_{1}/2-v_{c}+\lambda^{2}z/2=U-v_{c}.
$$
取 $dR$ 得
$$
         h=v_{1}-v'_{1}-(1-e^{-\lambda})Z+\lambda z
                   =\lambda(z'+z)+e^{-\lambda}c/\lambda ,
$$
此处 $z'$ 为长度导数，使用 $-v'_{1}=F'$。这些未取投影的积分只在一枚纤维或紧中心内计算，逐纤维真实质量谱的线性增长足以换序。按[径向稿 (4)](radial.md)，$\lambda^{2}(z-z'')=2U-2c/\lambda$，代入即得 (2)。

在实轴导数稿的两个分部积分恒等式中保留原项，得到
$$
 \begin{aligned}
    \Re\langle f,G^{2}f\rangle_{\mathscr H}
       &=\|R f\|_{\mathscr H}^{2}+2\|j\|^{2},\\
    \|R f\|_{\mathscr H}^{2}-\tfrac14\|G f\|_{\mathscr H}^{2}
       &=\tfrac34\|R f-H f\|_{\mathscr H}^{2}+\|\lambda h\|^{2}.
 \end{aligned}                                                       \tag{3}
$$
第二式展开后只需 $\Re\langle R f,H f\rangle_{\mathscr H}=\|H f\|_{\mathscr H}^{2}+\|\lambda h\|^{2}$，故 $\lambda h$ 在普通内部空间中。用 $D=X-P_{+}$，代入 $6D(0)=\|G f\|_{\mathscr H}^{2}+\Re\langle f,G^{2}f\rangle_{\mathscr H}$ 及 $\|G f\|_{\mathscr H}^{2}=9D(0)/4-D''(0)$，得
$$
  \|U-v_{c}\|^{2}+\tfrac12\|\lambda h\|^{2}
               +\tfrac38\|R f-H f\|_{\mathscr H}^{2}
     =12J_{a}-\tfrac52(L(1)-L'(1))-\tfrac{23}{16}\delta-\tfrac52 F_{*}.
                                                                    \tag{4}
$$
这里 $P_{+}''(0)=4F_{*}$。又 $\|\psi\|_{2}^{2}=1/2$，对分子的平方乘 $\lambda^{-2}$ 分部积分即可。令 $\tau(\lambda)=2\langle c,U(\lambda)\rangle$，下节给 $\int\tau\psi=2\delta+2B-4L(1)$。用 $\|U\|^{2}=2B-V$ 得 $\|U-v_{c}\|^{2}=4L(1)-3\delta/2-V$。于是
$$
 \boxed{\begin{aligned}
  \tfrac{13}{2}L(1)-\tfrac52 L'(1)-12J_{a}
        +\tfrac12\|\lambda h\|^{2}
        +\tfrac38\|R f-H f\|_{\mathscr H}^{2}
                 =\tfrac1{16}\delta+V-\tfrac52 F_{*} .
 \end{aligned}}                                                     \tag{5}
$$

## 标量方程的对偶测试

用[余弦稿 (6)–(8)](cosine.md)的 $a_{0}$、$a$，写 $b_{*}=(a-\delta a_{0})/\lambda$。有
$$
              (1-\partial_{\lambda}^{2})b_{*}=\tau/\lambda^{2},
                         \qquad \int \lambda b_{*}=2B .
$$
取实函数 $k$，令 $k_{1}=\int_{0}^{\infty}\lambda e^{-\lambda}k(\lambda)d\lambda$。下面用满足
$$
     (1-\partial_{\lambda}^{2})Y_{k}
                        =\lambda(k(\lambda)-k_{1}),\qquad
              Y_{k}(0)=Y'_{k}(0)=0,\qquad Y_{k}(\lambda)=O(1+\lambda)
$$
的测试。置 $\Psi_{k}=Y_{k}/\lambda^{2}$，则
$$
       \int ka=\delta\int ka_{0}+2B k_{1}
                                            +\langle\tau,\Psi_{k}\rangle .
                                                                    \tag{6}
$$
合法性可用光滑对数截断。本文 $k$ 有界，$Y_{k}=O(\lambda^{3}),Y_{k}'=O(\lambda^{2})$ 在零端成立，长端 $Y_{k}=O(\lambda)$ 且 $Y_{k}'=O(1+\lambda)$，例如用指数 Green 核。$b_{*},\lambda^{2}b_{*}$ 二次可积，见余弦稿 (8) 前的上盖。因而在截断后的 $Y_{k}$ 上作用 $1-\partial^{2}$，导数误差对 $b_{*}$ 的配对趋零，$\langle\tau,\Psi_{k}\rangle$ 亦绝对可积。

对 $k=e^{-t\lambda}$，$0<t<1$，写 $\Psi_{t}$ 代表此测试，有
$$
 \begin{aligned}
   \lambda^{2}\Psi_{t}
        &=\frac{\lambda e^{-t\lambda}}{1-t^{2}}
             +\frac{2t(e^{-\lambda}-e^{-t\lambda})}{(1-t^{2})^{2}}
             -\frac{\lambda}{(1+t)^{2}},\\
      \Psi_{t}
        &=-\int_{0}^{t}\frac{e^{-u\lambda}}{(1+t)^{2}}du
            +\int_{t}^{1}\frac{2t(1-u)e^{-u\lambda}}{(1-t^{2})^{2}}du.
 \end{aligned}
$$
第一式直接代入，第二式为初等积分。两份密度各自的总质量为 $t/(1+t)^{2}$。对 $k=e^{-\lambda}$ 与 $k=\lambda e^{-\lambda}$ 分别得
$$
         \Psi_{1}=-\psi/4,\qquad
         \Psi_{\lambda e^{-\lambda}}=-\psi/4+\lambda e^{-\lambda}/6 .
$$
前者在 (6) 中即给上节用过的 $\int\tau\psi$，因为 $L_{0}(1)=1/2$。

对 $k(\lambda)=\int_{0}^{1}t e^{-t\lambda}dt$，将两份密度乘 $t$ 积分，合成
$$
        \tfrac12-\log 2+\tfrac12\big((1+u)\log(1+u)+(1-u)\log(1-u)\big).
$$
该函数在 $[0,1]$ 上积分为零，导数为 $\operatorname{arctanh}u$。对 $u$ 作分部积分并展开其原函数，置
$$
       \psi_{i}(\lambda)=\lambda\int_{0}^{1}u^{i}e^{-u\lambda}du,
                    \qquad \psi_{1}=\psi,\qquad b=\log2-1/2 .
$$
得
$$
     \Psi_{k}=-b\psi+\sum_{j\ge1}
             \frac{\psi_{2j+1}}{(2j-1)(2j)(2j+1)} .
$$
系数之和为 $b$，因密度原函数在一处为零。正项收敛由 $\psi_{i}\le\psi$ 支配。以上先在每个固定 $\lambda$ 积分，得到的测试满足 (6) 所列条件，故不要求 $\tau$ 绝对可积。

记
$$
 \Phi=(12b-9/4)\psi+\tfrac5{12}\lambda e^{-\lambda}
                    -12\sum_{j\ge1}\frac{\psi_{2j+1}}{(2j-1)(2j)(2j+1)} .
                                                                    \tag{7}
$$
将 (6) 用于 (5) 的三项，以[实轴导数稿末节](derivative.md#标量部分的常数)的 $L_{0}(1)=1/2,\ L_{0}'(1)=-1/6,\ J_{a_{0}}=3/2-\pi^{2}/8$，得到
$$
 \begin{aligned}
  \tfrac{13}{2}L(1)-\tfrac52 L'(1)-12J_{a}
     =\left(\tfrac{11}{3}-18+\tfrac32\pi^{2}\right)\delta
                            +(\tfrac{33}2-24\log2) B+\langle\tau,\Phi\rangle .
 \end{aligned}                                                       \tag{8}
$$

## 两个初等积分界

记 $\ell(\lambda)=\lambda e^{-\lambda/8}$。下面用到
$$
              \|\Phi\|_{2}<0.18,\qquad
                     \langle\ell,\Phi\rangle>-1.07 .               \tag{9}
$$
为便于复核，给出只含有理数和对数的估计。令 $I_{j}=\int_{0}^{1}u^{j}(1+u)^{-3}du$，则
$$
    \langle\psi_{i},\psi_{j}\rangle=\frac{2(I_{i}+I_{j})}{i+j-1},
       \quad \langle\lambda e^{-\lambda},\psi_{j}\rangle=2I_{j},
       \quad \|\lambda e^{-\lambda}\|^{2}=1/4 .
$$
第一式先积 $\lambda$，再在单位正方形内按 $u<v,\ u>v$ 分开，较小变量除以较大变量。将 (7) 截到 $j=3$，记 $\gamma_{i}$ 为依次乘在 $\psi_{1},\psi_{3},\psi_{5},\psi_{7}$ 上的系数，即 $12b-9/4,-2,-1/5,-2/35$。截断的平方范数为
$$
    \frac{25}{576}+\frac53\sum_{i}\gamma_{i}I_{i}
                +\sum_{i,j}\frac{2(I_{i}+I_{j})}{i+j-1}\gamma_{i}\gamma_{j}
                                                        <0.0309 .
$$
可将 $I_{1}=1/8$ 及下表上下界按各项符号代入。取 $0.69314718<\log2<0.69314719$，用 $I_{j}=G_{j-1}-I_{j-1}$，$G_{j}=H_{j-1}-G_{j-1}$，$H_{j}=1/j-H_{j-1}$，$I_{0}=3/8,\ G_{0}=1/2,\ H_{0}=\log2$ 即可，三列对应分母 $(1+u)^{3},(1+u)^{2},1+u$。

| $j$ | $I_j$ 下界 | $I_j$ 上界 |
| --- | --- | --- |
| 3 | 0.04555842 | 0.04555849 |
| 5 | 0.02686146 | 0.02686164 |
| 7 | 0.0189090 | 0.0189095 |
| 9 | 0.014558 | 0.014560 |

余项范数至多 $(12b-2-1/5-2/35)\sqrt{4I_{9}/17}<0.0036$，因为 $\psi_{i}\le\psi_{9}$ 于 $i\ge9$。与 $\sqrt{0.0309}$ 相加得首式。

次式用 $\psi_{2j+1}\le\psi_{3}$，故
$$
      \langle\ell,\Phi\rangle
         \ge (12b-9/4)\frac{512}{81}
                          +\frac56(8/9)^{3}-12b\langle\ell,\psi_{3}\rangle .
$$
其中 $\langle\ell,\psi\rangle=512/81$ 由 $\psi$ 的显式式子。取 $p=1/8$，
$$
 \langle\ell,\psi_{3}\rangle
   =2\int_{0}^{1}\frac{u^{3}}{(u+p)^{3}}du
   =2\left(1-3p\log9+\frac{3p}{1+p}
                     -\frac{p}{2}\left(1-\frac{p^{2}}{(1+p)^{2}}\right)\right).
$$
用 $\log9>2.197$ 即得 (9)。所列对数区间可直接由 $\log x=2\sum_{k\ge0}t^{2k+1}/(2k+1)$，$t=(x-1)/(x+1)$ 和几何尾得到。

## 边界项给出的额外下盖

置
$$
         \alpha=\frac{43}{48},\qquad
         c_{0}=\frac32\pi^{2}-\frac{691}{48},\qquad
         c_{1}=24\log2-\frac{1417}{96},\qquad
         u=U+\alpha^{-1}\Phi c .
$$
由 (5)、(8) 和 $\tau=2\langle c,U\rangle$，用 $V=2B-\|U\|^{2}$ 完成平方，
$$
 \boxed{\begin{aligned}
    \left(c_{0}-\alpha^{-1}\|\Phi\|^{2}\right)\delta
      &+\alpha\|u\|^{2}+\tfrac12\|\lambda h\|^{2}
                        +\tfrac38\|R f-H f\|_{\mathscr H}^{2}\\
      &+\tfrac52\left(F_{*}-\frac{B+2V}{48}\right)=c_{1}B .
 \end{aligned}}                                                     \tag{10}
$$
最后一项在 $B>0$ 严格为正，由速度稿 (3)。

对 (2) 用 $\ell c$ 测试，$\lambda\partial_{\lambda}$ 的形式伴随为 $-\lambda\partial_{\lambda}-1$，故
$$
    \langle u,\ell c\rangle-
        \frac12\langle\lambda h,(3+7\lambda/8)e^{-\lambda/8}c\rangle
                  =\delta\langle\ell,\psi+\alpha^{-1}\Phi\rangle .
$$
先在正紧带使用对数截断。导数误差由 $\lambda h\in L^{2}$ 和 $\ell/\lambda\in L^{2}$ 的尾消失。又 $\|\ell\|^{2}=128$，$\|(3+7\lambda/8)e^{-\lambda/8}\|^{2}=218$。于是
$$
  \boxed{\quad \alpha\|u\|^{2}+\tfrac12\|\lambda h\|^{2}
      \ \ge\ \frac{\delta\,\langle\ell,\psi+\alpha^{-1}\Phi\rangle^{2}}
                             {128/\alpha+109}
      \ >\ 0.104\,\delta .\quad}                                    \tag{11}
$$
最后一步用 $512/81-1.07/\alpha>5.12$，分母小于 $252$，且 $5.12^{2}/252>0.104$。有 $c_{0}>0.408,\ c_{1}<1.876$，$\alpha^{-1}\|\Phi\|^{2}<0.037$。代入 (10)，得 $1.876 B>(0.408-0.037+0.104)\delta>1.876\delta/4$，即 (1)。

**边界。** 这里的导数和跃迁由完整换轴候选输入给出。没有证明 $B$ 达到 $\delta$，也没有排除介于这两者之间的模型。
