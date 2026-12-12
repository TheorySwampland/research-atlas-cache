# 二位置分支的三重数排除

本端 ising-c2-08，Lacia。采用[二重排除](rank.md)和[高次质量矩](euler.md)的候选上游，仍在伸缩不变概率与有限剪切系数下，取 $\|d\|=1$、二位置分支和 $T=iC:\mathcal V_A\to\mathcal N$ 有界。这里 $A$ 是真长度的角算子。另作下列两项前提。

* 在 $d$ 的无量纲角谱下，几乎处处内部重数至多为三。
* $t=Td$ 与 $Tt$ 均在 $\operatorname{Dom}A$。后一向量因前一项和图条件而有定义。

则有矛盾。第二项可改为在上述角谱上几乎处处可由可数个可测集覆盖，每个集上的角空间均由 $A,T$ 保持且两者在其上有界。不同集允许不同上盖。**未证明这些重数和角域前提适用于实际模型。**

## 角矩阵的确定

取[调和转移](transfer.md)的 $\theta$ 坐标，$\psi'=1$ 的区间内记 $u=u_\psi,\ B_1=d+u,\ b_1=B_1-t$，各向量均保留相对于 $\sigma_d$ 的绝对连续分量。可逐段取 $\psi$，以下等式按 $\sigma_d$ 几乎处处理解。先说明第二项前提如何给出可用的局部矩阵。

对 $z=t,Tt$，若 $z$ 在二位置角谱上且 $z\in\operatorname{Dom}A$，则 $Az,Tz$ 的谱测度都对 $z$ 的测度绝对连续。实际上 02 [角型引理](../../20261211-ising-c4-02-entropy/seam/connection.md#一个角型引理)给 $AFz=FAz$，$F$ 为角读数多项式。对 $z$ 的零测集，用一致有界的这类乘子逼近指标，按 $z,Az,Tz$ 三份测度之和取二次逼近。闭性先给 $Az$ 在该集上为零，故 $Fz$ 在算子图趋零，再由 $TFz=FTz$ 及 $T$ 的图界得 $Tz$ 亦为零。同一逼近给任意有界谱乘子的两个等式。由[角纤维内的两列](rank.md#角纤维内的两列)知 $d,u$ 已有这些性质，特别 $t$ 对 $d$ 绝对连续，故可依次用于 $t,Tt$。

逐点取 $d,t,u,Tt$ 的张成空间，$d,t$ 已正交非零。若它为三维，便是全部纤维。分成可数个可测集，在每个集上选择三枚基向量，使 Gram 矩阵与逆矩阵及各列的 $A,T$ 像的范数有界。由上段可用任意有界可测系数，$A,T$ 便在该集上由有界矩阵作用。若张成空间为二维，则 $B_1=t/(2\|t\|^2)$ 且 $Tt=-\|t\|^2d$，由两列调和式 $Ad=9d/4-3t,\ Au=25u/4-5Tu$，这个二维子空间已由 $A,T$ 保持，可同样分集。在此子空间仍可用[高次质量矩 (3)](euler.md#任意质量矩的标量式)，因为只需从 $fd$ 起步的质量幂在其中按点作用。故[该稿 (2)](euler.md#结论)迫使 $B_1-t$ 非零又与 $t$ 正交，二维情形不可能。若一开始采用第二项的替代前提，则直接在各有界集用同一结论。

现已知 $d,t,b_1$ 是三枚两两正交的向量，
$$
          \|d\|^2=1,\qquad \|t\|^2=\tfrac12,\qquad
                   \gamma=\|b_1\|^2>0 .
$$
$b_1$ 垂直于 $T$ 在 $d$ 上的循环空间，故该循环空间恰为二维。于是 $Tt=-d/2,\ T b_1=0$。自伴性与两列调和式给
$$
 \begin{gathered}
      Ad=\tfrac94 d-3t,\qquad
      At=-\tfrac32 d+p t+q b_1,\qquad
      A b_1=2\gamma q\,t+s b_1,\\
          p+2\gamma q=\tfrac{33}4,\qquad q+s=\tfrac{25}4 .
 \end{gathered}                                                     \tag{1}
$$
例如第二枚角向量是 $t+b_1-d$，将其代入 $(A-25/4+5T)u=0$ 即得。

## 第三次与第四次质量矩

写 $x=\lambda,\ H=\mathsf M^2$，在上述纤维内有
$$
      H=-\partial_x^2-\frac{2T}x\partial_x+\frac V{x^2},
                     \qquad V=A-1/4+T .
$$
给定实 $\ell$，令 $L$ 在 $d,t,b_1$ 的对角为 $1,1,\ell$，并令
$$
  Kd=t+b_1,\qquad Kt=-d/2-b_1,\qquad Kb_1=-\gamma d+2\gamma t,
          \qquad D_1=L\partial_x+K/x .
$$
$K$ 斜对称，故 $D_1$ 形式斜对称，且 $D_1(fd)=f'd+fB_1/x$。对非零实 $f\in C_c^\infty(0,\infty)$，由[调制后的矩式 (3)](euler.md#任意质量矩的标量式)知
$$
        \int\langle D_1(fd),H^k(fd)\rangle dx=0
                                     \qquad(k=1,2,\ldots).          \tag{2}
$$
用 $[T,L]=0$ 直接展开，
$$
 \begin{aligned}
    [H,D_1]&=x^{-2}M\partial_x+x^{-3}N,\\
    M&=2K-2[T,K]+[V,L]-2LT,\qquad
    N=-2K+2TK+[V,K]+2LV .
 \end{aligned}
$$
对 $d$ 有 $Md=Nd=0$，其中 $Nd=0$ 正是 $t+b_1-d$ 的调和式。对 $t$ 有
$$
 \begin{aligned}
       Mt&=((1-\ell)q-3)b_1,\\
       \langle t,Nt\rangle&=(18-8\gamma q)/2 .
 \end{aligned}
$$
置
$$
      z=H(fd)=(-f''+2f/x^2)d+c_f t,\qquad
                     c_f=-2(f'/x+f/x^2)\not\equiv0 .
$$
在 (2) 的 $k=3$ 移动一枚 $H$ 后，用 $[H,D_1](fd)=0$，得
$$
        0=2\int\langle D_1 z,H z\rangle dx
          =\int\langle z,[H,D_1]z\rangle dx
          =\frac{18-8\gamma q}2\int c_f^2\,\frac{dx}{x^3}.
$$
这里 $M$ 斜对称，$N+M$ 对称，因而 $Nd=Md=0$ 也消去第一行的交叉项。故 $\gamma q=9/4$。

现在取 $\ell=1-3/q$。则 $M=0$，因为该斜对称矩阵已消去 $d,t$。$N$ 对称，按 (1) 有 $Nt=q(3-2\gamma)b_1$。在 $k=4$ 同理得到
$$
     0=2\int\langle Hz,[H,D_1]z\rangle dx
       =2\gamma q^2(3-2\gamma)\int c_f^2\,\frac{dx}{x^5} .
$$
第二步用了 $Hz$ 的 $b_1$ 系数是 $q c_f/x^2$。于是
$$
 \boxed{\qquad
       \gamma=\tfrac32,\qquad q=\tfrac32,\qquad
                p=\tfrac{15}4,\qquad s=\tfrac{19}4,\qquad \ell=-1 .
              \qquad}                                               \tag{3}
$$
代回可验 $L^2=I,\ LK+KL=2T,\ LK-K^2=V$，即 $H=-D_1^2$ 的局部微分式。因此这些**调制后的**矩本身全部相容。由 (3)，三列的范数和矩阵已是常数，各角集上的公式可作正交求和。任意角系数二次可积的三列波乘紧支光滑径向函数，都在 $H$ 各阶算子域内，且有按 (3) 逐次作用的等式。这里只用各次闭图，无须角集全局约化质量。

## 零阶角项

以下取 $\beta(w(\theta))>0$ 的相对紧角区间 $I$。记
$$
    b_0(\theta)=\beta(w(\theta)),\qquad
                    \alpha=\frac{b_0'}{2b_0}.
$$
把 $J$ 的输出只投到上述三列，记为 $\Pi J$。对实光滑紧支的径向 $f$ 和角函数 $\phi$ 支在 $I$，有
$$
 \boxed{\quad
    \Pi J(f\phi d)=\phi' D_1(fd)+\phi\, Y_f,\qquad
         Y_f=(\alpha d+m_0 t+n_0 b_1)(f'+f/x).
       \quad}                                                       \tag{4}
$$
$m_0,n_0$ 是局部二次可积的实可测系数。第一项由[角调制的链式法则](rank.md#角调制)给出。说明第二项时，在小盒内写 $P=xf/\sigma$，乘角截断在盒内恒一。因径向坐标与自身的转动二重对易子为零，$J(PZ)$ 在该盒内只含 $P_x$ 乘 $J(x Z)$ 的局部值。这里 $x$ 也取盒内紧支延拓，用[转动局部性](transfer.md#转动的局部性)及两位置光滑恢复，故局部值相容。伸缩使 $J(x Z)$ 的投影在 $x$ 上为 $\sigma/x$ 乘角向量。由 $B(P,Q)=-P_x Q_\theta-P_\theta Q_x$ 对 $d$ 槽分部，有
$$
                J_0P=(\partial_x-1/x)\partial_\theta P+\alpha P_x .
$$
这给 $\alpha$ 分量，另两列可按 (3) 的正交基直接读取。

对 $k\ge0$ 和紧支实径向 $f,g$，设
$$
                    I_k(f,g)=\int\langle D_1(fd),H^k(gd)\rangle dx.
$$
因 $H=-D_1^2$，此量反对称且与角度无关。在 $J$ 与 $H^k$ 的对易配对中代入 $f\phi d,g\chi d$。该配对由共同谱截断直接成立，两测试都在 $J$ 普通域和 $H^k$ 普通域。用 (4)，角导数项为 $\int b_0(\phi\chi)' I_k(f,g)\,d\theta$。分部后留下几乎处处的
$$
  \int\langle R_f,H^k(gd)\rangle dx
            =\int\langle H^k(fd),R_g\rangle dx,\qquad
                    R_f=Y_f-\alpha D_1(fd) .                       \tag{5}
$$
取可数稠密测试即可令例外集与 $f,g,k$ 无关。

## 第五次质量矩

将 (5) 在一枚纤维按局部微分式读取。令
$$
 \begin{gathered}
       H_z=-z(z-1)I-2zT+V,\qquad
       P_k(z)=H_{z-2k+2}\cdots H_z d,\\
       S(z)=\alpha d+((z+1)m_0-\alpha)t+
                                     ((z+1)n_0-\alpha)b_1 .
 \end{gathered}
$$
本节 $P_k$ 未除去标量因子。作用在 $f=x^z$ 时 $R_f=x^{z-1}S(z)$。因此 (5) 即多项式恒等式
$$
              r_k(z)=r_k(2k-z),\qquad
              r_k(z)=\langle S(2k-z),P_k(z)\rangle .
$$
具体验证可把 $R^*H^k(\cdot\,d)$ 写成 $x^{-2k-1}r_k(x\partial_x)$，以 $dx$ 为测度取形式伴随后变为 $x^{-2k-1}r_k(2k-x\partial_x)$。

给出所需的三个精确代入值。记 $p_k(y)=P_k(k+y)/(k+y+1)$，三元组为 $d,t,b_1$ 系数。按下式连乘即可核算
$$
 H_z=\begin{pmatrix}
    -z^2+z+2&z-2&0\\
    -2(z+1)&-z^2+z+7/2&9/2\\
    0&3/2&-z^2+z+9/2
   \end{pmatrix},
 \qquad
       p_1(y)=(1-y,-2,0),\quad
       p_k(y)=H_{y-k+2}\,p_{k-1}(y+1).
$$

| $k$ | $y$ | $p_k(y)$ | $p_k(-y)$ |
| --- | --- | --- | --- |
| $3$ | $1$ | $(-18,18,0)$ | $(12,12,-6)$ |
| $4$ | $1$ | $(-144,207,147)$ | $(0,135,63)$ |
| $5$ | $2$ | $(4779,-5670,-4212)$ | $(-945,-3294,-1404)$ |

在 $z=k\pm y$ 作差，内积的三份权依次为 $1,1/2,3/2$，得到
$$
 \begin{gathered}
          m_0+3n_0=4\alpha,\qquad 2m_0+7n_0=5\alpha,\\
                 100224\alpha-38016m_0-134784n_0=0 .
 \end{gathered}
$$
前两式给 $m_0=13\alpha,\ n_0=-3\alpha$。末式左边化为 $10368\alpha$，故 $\alpha=0$。于是实解析的 $\beta$ 恒为常数，归一后为一。由 (3)，$\|b_1\|^2=3/2$ 几乎处处，故
$$
           \int_0^1\|b_1\|^2\frac{\beta}a\,dw=\infty ,
$$
与[端点代价 (1)](euler.md#全部纤维的端点代价)矛盾。

**边界。** 三重数是对 $d$ 所见的几乎全部二位置纤维作的上限。若只在某一小集上取得三重，(3) 仍可用于有界矩阵块，但 (5) 中的角导数测试不能直接支在任意可测集上。最后的发散也要用到端点，故本页未把结论写成逐个纤维至少四重。
