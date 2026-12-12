# 三个分隔自旋下，单星给出最大的三次预测量

本页为有限图候选证明，不依赖[六站证书](minor.md)。出发点是 06 端的[三枚已知符号与五站 Schur 补][five]。问题在于增添隐藏自旋时，原来的一维三次余项还可以被它们线性预测多少。以下给出在保持三端边际不变时的精确上界。为便于核验，先把核心写成任意三份非负实场的不等式。

## 三份共同实场

在任意有限零场二体铁磁 Ising 图上，给定三个逐项非负的有限向量 $a_1,a_2,a_3$。可重叠。四种符号记为 $s^0=(+,+,+)$ 与 $s^i$（第 $i$ 项为正，另两项均负），$i=1,2,3$。写
$$
   h_t=\sum_{l=1}^3 s_l^t a_l,\qquad
   Z_t=E_0 e^{h_t\cdot\sigma},\quad
   m_t=E_{h_t}\sigma,\quad C_t=\operatorname{Cov}_{h_t}(\sigma).
$$
这里 $t=0$ 指三项全正，$E_0$ 仍是未加场期望。设
$$
 b=\frac14\sum_{t=0}^3m_t,\quad
 P=\prod_{t=0}^3 Z_t,\qquad
 \Delta_i=Z_0 Z_i-Z_j Z_k \quad(\{i,j,k\}=\{1,2,3\}).
$$
每个 $\Delta_i\ge0$。事实上令三个独立公平端点自旋 $\eta_l$ 以 $a_l$ 连接原图，联合 Gibbs 律边际在端点 $s$ 处的权为 $Z(s)=E_0\exp((\sum s_l a_l)\cdot\sigma)$。它满足 FKG 格条件，且 $Z(-s)=Z(s)$，故给定第 $i$ 端正后另两端的二乘二行列式非负。还有 $Z_0\ge Z_i$，直接将磁场展开并使用零场偶矩非负。

先设 $\Delta_1\Delta_2\Delta_3>0$，置
$$
      \gamma=\frac{16P^2}{\Delta_1\Delta_2\Delta_3},\qquad
      R_t= Z_t C_t-\frac{\gamma}{Z_t}\,bb^{\mathsf T}.
$$
则有以下**半正定**比较，测试向量可任意赋号。
$$
 \boxed{\qquad
 R_0\succeq0,\qquad R_t+R_u\succeq0\ (t\ne u),\qquad
             \sum_{t=0}^3 w_t R_t\succeq0
                 \quad(w_0\ge w_i\ge0,\ 1\le i\le3).
 \qquad}                                                           \tag{1}
$$
第三项包含前两项。这里没有声称 $R_i$ 在 $i\ne0$ 时分别半正定。若某个 $\Delta_i=0$，则 $b=0$。第一项等价于
$$
          \left(P\sum_{t=0}^3 v^{\mathsf T}m_t\right)^2
            \ \le\ Z_0^2\, C_0[v,v]\,\Delta_1\Delta_2\Delta_3 .       \tag{2}
$$
任一单隐藏站同时取等，即下面的单星。

## 两种相反的协方差比较

对任意同图实场 $h\ge |u|$，以 $Z(h)$ 记未加场归一的配分，$C(h)$ 记当前协方差。需要同时使用
$$
       C(h)\preceq C(u),\qquad Z(h)^2 C(h)\succeq Z(u)^2 C(u).     \tag{3}
$$
第一项见 t13s [双鬼点与绝对场的比较][loewner]。简述其证明。接两枚额外自旋 $p,q$，连向原图的键分别为 $(h+u)/2,(h-u)/2$，仍取零场。任给线性自旋读数，在其中减去给定两端的条件均值即得余项 $V$，它仍为线性读数，且 $E[V\sigma_p]=E[V\sigma_q]=0$。由 [Ding–Song–Sun 推论 1.3][dss]，沿 $V$ 的有号实场改变时，两端截断二点在零处取得最大值。故 $\kappa_4(\sigma_p,\sigma_q,V,V)=\operatorname{Cov}(\sigma_p\sigma_q,V^2)\le0$。这正给第一项，因为同号与异号的条件方差分别为两边的二次型。

第二项取两份原图独立自旋 $\sigma,\tau$，$S=(\sigma+\tau)/2,\ D=(\sigma-\tau)/2$。对 $v$ 测试左边得 $2E_{0,0}[D(v)^2 e^{2h\cdot S}]$。给定逐站同异号标签，$D,S$ 在各自诱导子图上为独立零场双倍键铁磁。将 $S$ 的指数按偶矩展开，逐项绝对值比较即得第二项。此处先保留完整的 $D(v)^2$，故对有号 $v$ 也成立。

## 保留第三端后配方

任选互异 $i,j,k$。只把第 $i$ 端作为额外站保留，另两端分别给 $a_j+a_k$ 和 $a_j-a_k$，在保留端处皆给零。记
$$
     A=Z_0+Z_i,\qquad B=Z_j+Z_k,\qquad
     V_+=4Z_0Z_i/A^2,\qquad V_-=4Z_jZ_k/B^2.
$$
两种场的配分与 $A,B$ 只差同一因子。$V_\pm$ 是第 $i$ 端的方差。给定三个端点的均值是奇函数，故有唯一的展开
$$
      E[\sigma\mid\eta]=\sum_{l=1}^3 p_l\eta_l+b\eta_1\eta_2\eta_3.
$$
三次系数恰是前述 $b$。对任意有号 $v$ 及 $z\in\mathbb R$，在保留端和原图上读
$v^{\mathsf T}\sigma+(z-v^{\mathsf T}p_i)\eta_i$。按全方差公式，在两种场下其方差分别是
$$
 \begin{aligned}
 U_+(z)&=\frac{Z_0 C_0[v,v]+Z_i C_i[v,v]}A + V_+(z+d)^2,\\
 U_-(z)&=\frac{Z_j C_j[v,v]+Z_k C_k[v,v]}B + V_-(z-d)^2,
                          \qquad d=v^{\mathsf T}b.
 \end{aligned}
$$
由 (3)，对所有 $z$ 同时有 $U_-(z)-U_+(z)\ge0$ 与 $A^2U_+(z)-B^2U_-(z)\ge0$。两个二次项系数分别为
$$
    V_--V_+=\frac{4\Delta_j\Delta_k}{A^2B^2},\qquad
                  A^2 V_+-B^2 V_-=4\Delta_i .
$$
若 $\Delta_i=0$，第二式给一条恒非负的仿射函数，故线性系数 $2d(A^2V_++B^2V_-)$ 为零。由 $v$ 任意得 $b=0$。

现在三项 $\Delta$ 均正。对第一条二次式取最小值，扣除的常数是
$$
      \frac{4V_+V_-}{V_--V_+}d^2
       =\frac{16P}{\Delta_j\Delta_k}d^2
       =\gamma d^2\left(\frac1{Z_j Z_k}-\frac1{Z_0 Z_i}\right).
$$
第二条相应扣除
$$
      \frac{4 A^2 B^2 V_+ V_-}{A^2V_+-B^2 V_-}d^2
       =\frac{16P}{\Delta_i}d^2
       =\gamma d^2\left(\frac{A^2}{Z_0 Z_i}-\frac{B^2}{Z_j Z_k}\right).
$$
故以 $r_t=R_t[v,v]$ 记余项，恰得
$$
            \frac{r_j+r_k}{B}\ \ge\ \frac{r_0+r_i}{A},
         \qquad A(r_0+r_i)\ \ge\ B(r_j+r_k).                      \tag{4}
$$
有 $A>B>0$，因为 $Z_0Z_i>Z_jZ_k$ 与 $V_->V_+$ 合用即可。于是 $r_0+r_i$ 及 $r_j+r_k$ 都非负。再对不保留额外自旋的原图用 (3) 第二项，$h_0\ge|h_i|$ 给出 $Z_0 r_0\ge Z_i r_i$。若 $r_0<0$，则全部 $r_i<0$，不可能。故 $r_0\ge0$。若其余三项中有负数，只可能有一项，且其绝对值至多 $r_0$，这就证明 (1) 的加权形式。

## 与同一边际的单星比较

三端边际总可由三条直接非负键表示，因为其对数权是三变量偶函数，$jk$ 键强为 $\frac14\log(Z_0 Z_i/(Z_j Z_k))$。当三个 $\Delta$ 都正，也可仅用一枚隐藏站连接三端。记原三端零场二点为 $g_{ij}$，令新星的三个键为
$$
                l_i=\operatorname{arctanh}
                     \sqrt{g_{ij}g_{ik}/g_{jk}} .
$$
直接键全正使 $g_{jk}>g_{ij}g_{ik}$，这是给定 $\eta_i$ 后另外两端的严格正协方差。新星给出的二点与原值相同，三端偶律遂完全相同。取 $u_t=l\cdot s^t$，有 $Z_t=K\cosh u_t$，其中 $K>0$ 为公因子。

在新星上 $C_t^*=\cosh^{-2}u_t$，$b_*=\frac14\sum_t\tanh u_t$。展开得
$$
   \Delta_i=K^2\sinh(2l_j)\sinh(2l_k),\qquad
     4b_*=-\frac{\prod_i\sinh(2l_i)}{\prod_t\cosh u_t}.
$$
因此 $Z_t^2 C_t^*=K^2=\gamma b_*^2$，验证同时取等。

再给三个端点任意外部零场铁磁宿主，且内外只在端点相接。写 $w_t$ 为外部给定三端的权，按翻号成对。$w_0\ge w_i\ge0$，可用外部配分展开证明，也可直接用三端零场偶律有非负二点。用真实边际按 $w_t Z_t$ 归一后平均，定义 $\overline C=\sum_t w_t Z_t C_t/\sum_t w_t Z_t$，星上按同一权得 $\overline C_*$。由 (1)，
$$
        \overline C\succeq \frac{\overline C_*}{b_*^2}bb^{\mathsf T},
              \qquad b^{\mathsf T}\overline C^{-1}b
                           \le b_*^2/\overline C_* .                \tag{5}
$$
右式用左式测试 $\overline C^{-1} b$。所有内部协方差在有限耦合下严格正定。此处的 $\overline C$ 是给定端点后的条件协方差的平均，尚未计入三次项本身的波动。

## 使用范围

[三端消去](terminal.md)将 (5) 换成整图逆二点的比较。这里所有外端的实场都来自同一组非负键，允许三个向量相互重叠。四个或更多端点的边际一般不由二点决定。没有用这一比较直接跨越三维大盒的分隔面。

[five]: ../../20261211-c4-06-exterior-response/inverse/five.md
[loewner]: ../../20261211-tangent-uniqueness/scale/spectrum.md
[dss]: https://arxiv.org/pdf/2107.09243#page=2
