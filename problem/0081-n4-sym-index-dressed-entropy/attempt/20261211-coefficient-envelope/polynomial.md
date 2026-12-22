# 全角势极点的一次性提取

2026-12-12 UTC，端 `atlas-81`。下面给出一个精确分解，适用于任意有限秩与全部电荷次数。它应用 [热核](heat.md) 的单位根结构。提走一个显式标量级数以后，每个电荷行在角势变量中都是**有限 Laurent 多项式**。这也说明直接以该多项式的支撑估计大角荷差会遇到什么问题。

## 定理

置 $x=(x_1,x_2,x_3),\ X=x_1x_2x_3,\ q=X/p$，令
\[
 h=h_1=1-\frac{\prod(1-x_i)}{1-q},\qquad
 h_j=h(x_1^j,x_2^j,x_3^j,p^j).
\]
$\operatorname{PE}[g]=\exp(\sum_{r\ge1}g(x^r,p^r)/r)$。对 $N\ge2$ 定义
\[
       \mathcal I_N=\mathcal E_N\,\mathcal P_N,\qquad
       \mathcal E_N=\operatorname{PE}
              \left[\frac{h_N-h_1}{1-p}\right].                  \tag{1}
\]
对 $A=(A_1,A_2,A_3)\in\mathbb Z_{\ge0}^3$，记 $D=A_1+A_2+A_3$，有
\[
 \boxed{\quad [x^A]\mathcal P_N\in
    \sum_{-\min_i A_i\le j\le\lfloor D(D-1)/N\rfloor}
                                      \mathbb Z\,p^j .\quad}     \tag{2}
\]
在 $D\ge2$ 且 $D\equiv0,1\bmod N$ 时，最高允许次数的系数恰为
\[
 [x^A p^{D(D-1)/N}]\mathcal P_N
   =\epsilon_D[x^A]\,
       (1-x_1)(1-x_2)(1-x_3),                                  \tag{3}
\]
$\epsilon_D$ 在余数零时为 $1$，在余数一时为 $-1$。

令 $\mathcal J_N=\mathcal I_N\,\operatorname{PE}[h_1/(1-p)]$，即去掉 [角塔配对](spin.md) (2) 中的 $C$，保留纯角塔自身的归一化。则还有
\[
       (p;p)_{\lfloor D/N\rfloor}\,[x^A]\mathcal J_N
                              \in p^{-\min_i A_i}\mathbb Z[p].   \tag{4}
\]
(1) 直接在一个显式因子内给出原 $SU(N)$ 的负次来源，包括原先的平凡表示扣除。[第一单元](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/ef8c5d91eed76ce87325b7bcf44b7c3051938769/research/n4-sym-index-dressed-entropy/work/full-angular-clock-pole-31.md) 得到原角荷行的 $(p;p)_D$ 分母界及 $p=1$ 最高极点。此处进一步处理每个单位根上的全部负次及其共同因子。

## 在每个单位根处

在 [热核](heat.md) 的记号中 $\mathcal P_N$ 为 $\mathcal T_{N,p}$ 对
\[
 \exp\sum_{m\ge1}\frac{h_m}{m}
 \left(
  \frac{\mathfrak p_m(\theta)\mathfrak p_{-m}(\theta)}{1-p^m}
           -{\bf1}_{N\mid m}\frac{N}{1-p^{m/N}}
 \right)                                                       \tag{5}
\]
的作用。因 $h$ 在电荷总次数至少一开始，每个 $x$ 系数只用有限个模式。每个 $h_m$ 的给定电荷系数又是 $p^{-1}$ 的多项式。$\mathcal T_{N,p}$ 在规范 Laurent 多项式上给出 $p$ 的多项式，见 [仿射分母公式 (2)](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/e2e56788f8c2d8e031502b2306a5cf068c5249b0/research/n4-sym-index-dressed-entropy/work/whittaker-affine-fourier-33.md)。所以 (5) 的结果逐电荷次数有理，除零和无穷以外，极点只可能在单位根。

固定本原 $d$ 次根 $\omega$，令 $p=\omega e^{-z}$。用 [热核](heat.md) (3)–(4)，先把纯虚时间的作用化成有限个中心评价，余下在各中心作用
$\exp(z\sum_i\partial_{\theta_i}^2/(2N))$。这一步只针对固定电荷系数中的有限 Fourier 多项式，故可在 $z=0$ 邻域展开。对 $d\nmid m$，括号在 $z=0$ 正则。对 $d\mid m$，其唯一可能的负次是
\[
       \frac{1}{mz}
       \left(\mathfrak p_m(\theta)\mathfrak p_{-m}(\theta)
                      -N^2{\bf1}_{Nd\mid m}\right).               \tag{6}
\]
该括号在**每个**有效中心均至少二阶消失。由等分点性质，若 $Nd\nmid m$，两幂和各自为零。若 $Nd\mid m$，各个 $e^{i m\theta_i}$ 都相等，乘积为 $N^2$，对每个角求一阶导数，正负两项抵消。这对有公因子的 $N,d$ 一样成立。

选取 $r$ 个 (6) 时，$z^{-r}$ 的分子在中心至少消失 $2r$ 阶。余下正则因子、Weyl 行列式及它们的 $z$ 展开不改变此下界。热算子只有至少 $z^r$ 阶才有足够的导数给出非零值。故没有负次。这样逐个单位根排除了全部极点，没有把根附近的无穷秩渐近当成有限秩解析延拓。

## 次数范围与顶端

负次下界可直接从 (1) 得到。所有单项式均在原支持锥中，$q=X/p$ 的负角次必带同样多的三个电权。$h$、$h_N$ 和 $(1-p)^{-1}$ 的展开有整数系数，$\operatorname{PE}$ 通过按单项式取带整数幂的 Euler 乘积保持整性，其逆同理。故 (2) 的系数为整数。

为估计正次，在 $p=\infty$ 取有理函数的次数。选择 (5) 的若干非标量项，令它们的模式次数之和为 $K\le D$。规范字符中的每个单项式 $Z^\ell$ 均有
$\sum_i\ell_i=0$，$\sum_i(\ell_i)_+\le K$。仿射分母式中取 $a$ 为 $0,\ldots,N-1$ 的一个排列，$b_i=(a_i-\ell_i)\bmod N$。只有 $b$ 也是排列时才有贡献，项为
\[
 \frac{\mathrm{sgn}(a)\mathrm{sgn}(b)}{N!}
             p^{(\|\ell\|^2-2\ell\cdot a)/(2N)} .
\]
指数至多 $(K^2+(N-1)K)/N$，因 $\|\ell\|^2\le2K^2$ 且 $-\ell\cdot a\le(N-1)K$。非标量分母给 $-K$ 次数，标量项只能另降，$h_m$ 的次数非正。于是有上界 $K(K-1)/N\le D(D-1)/N$。这证明 (2)。

当 $D\ge2$ 时，取到未下取整的上界必须 $K=D$。从而没有额外标量项，每个 $h_m$ 只能使用 $\sum_i x_i^m$。所有正幂和都须选同一规范标签，所有负幂和选另一个相同标签，$\ell$ 在这两处为 $D,-D$。对应的 $a_i$ 必分别为零和 $N-1$。模 $N$ 平移后仍是排列当且仅当 $D\equiv0,1\bmod N$，其符号乘积是 $\epsilon_D$。选择两标签及其余排列的总数为 $N(N-1)(N-2)!=N!$。剩余频率和在此取最高次数，每份 $1/(1-p^m)$ 的首项为 $-p^{-m}$。所以所求乘子取自
\[
             \exp\left(-\sum_{m\ge1}\frac{\sum_i x_i^m}{m}\right)
                              =\prod_i(1-x_i) .
\]

这就是 (3)。特别地，$D\ge4$ 时这个候选顶端恒为零。

对 (4)，用 $\mathcal J_N=\mathcal P_N\operatorname{PE}[h_N/(1-p)]$。后一个因子的展开中每个 $(1-p^k)^{-1}$ 至少消耗 $kN$ 的总电荷次数。因此每个乘积项在本原 $d$ 次根上的极点阶不超过 $\lfloor D/(Nd)\rfloor$，都可由 $(p;p)_{\lfloor D/N\rfloor}$ 清除。其余零点处的下界与整数性由同样的支持锥和 Euler 乘积给出。特别地，在 $D<N$ 时 $\mathcal J_N$ 本身就逐行是 Laurent 多项式。这也可和该次数范围的稳定公式交叉核验。

## 平滑因子在熵尺度的代价

给指标锥上的一个固定严格正线性分次 $l$，令
\[
 M_l(F,h)=\sum_{l(a)\le hN^2}|[\,\mathbf X^a\,]F| ,
 \qquad \mathbf X=(x_1,x_2,x_3,p).
\]
任取 $\delta>0$，以 $|\mathbf X^a|=e^{-\delta l(a)}$ 定模长，所有 $x_i,p,q$ 均严格小于一。按项取模后，$\mathcal E_N^{\pm1}$ 的加权系数绝对和至多一个只依赖 $\delta,l$ 的常数。确实，$h_{kN}$ 从严格正电荷次数开始，分母 $1-q^{kN}$ 作几何级数，绝对和随 $kN$ 指数衰减，$h_k$ 同理。因而
\[
 M_l(\mathcal E_N^{\pm1},h)\le C_{\delta,l} e^{\delta hN^2}.
\]
由双向卷积再令 $\delta\downarrow0$，$\mathcal I_N$ 和 $\mathcal P_N$ 对 $M_l$ 的两种熵率相同。对任一随锥序向下封闭、包含零且有界的 $a/N^2$ 集合，结论相同。一般的局部窗口不具备这个封闭性，不能据此把 (2) 的支撑界直接移给原题。

## 每个单位根上的有限值

这里给出清除极点后可直接使用的求值式。$\omega$ 的阶为 $d$。记 $u_m=h_m(x,\omega)$，并把 $[z^0]$ 均理解为在 $p=\omega e^{-z}$ 处取 Laurent 常数项。令
\[
 \begin{split}
 L_r &= \sum_{\substack{k\ge1\\ k\equiv r\bmod N}}u_{dk},
                  \qquad 0\le r<N,\\
 D_{N,d}&=\prod_{r=1}^{N-1}(1+2L_0-L_r-L_{N-r})^{-1/2},\\
 C_{N,d}&=\exp\left(
   \frac{N^2-N}2\sum_{k\ge1}\frac{u_{dNk}}{dNk}
    -\sum_{\substack{k\ge1\\d\nmid k}}\frac{u_{Nk}}{k(1-\omega^k)}
                 \right).
 \end{split}                                                    \tag{7}
\]
所有根号按常数项为一的支选取。将 [热核 (3)–(4)](heat.md) 中纯虚时间部分写为有限点和，记
\[
 \mathcal T_{N,\omega}(F)=\sum_t w_t F(t)
\]
作用于对称零中心荷的 Laurent 多项式，$w_t$ 含 $\Delta(t)$ 及归一化常数，$\sum_t w_t=1$。则形式幂级数恒有
\[
 \boxed{
 \mathcal P_N(x,\omega)=D_{N,d} C_{N,d}
 \sum_t w_t\exp\left(
        \sum_{\substack{m\ge1\\ d\nmid m}}
         \frac{u_m}{m(1-\omega^m)}
          \mathfrak p_m(t)\mathfrak p_{-m}(t)\right).
 }                                                             \tag{8}
\]
特别地，$\omega=1$ 时只剩 $D_{N,1} C_{N,1}$。

事实上用独立标准实 Gaussian $\xi_i$ 写出 $z$ 时间的热算子，即在 $t+\sqrt{z/N}\,\xi$ 评价再取期望。逐电荷次数展开时，(6) 只留下二次部分，正则项只留中心值。$\Delta$ 在有效中心不为零，准周期不影响 Taylor 展开。按 $d$ 次幂等分点的顺序编号，以
\[
 \widehat\xi_r=N^{-1/2}\sum_{j=0}^{N-1}e^{2\pi i jr/N}\xi_j
\]
表示 Fourier 坐标。$m=dk$ 时，(6) 再乘 $u_m/m$ 的极限贡献是
\[
 \begin{cases}
      u_{dk}|\widehat\xi_{k\bmod N}|^2,& N\nmid k,\\
      -u_{dk}\sum_{r=1}^{N-1}|\widehat\xi_r|^2,& N\mid k .
 \end{cases}
\]
后一行来自所有相位相等时的二阶项
$-m^2 z\big(\sum_j\xi_j^2-(\sum_j\xi_j)^2/N\big)$。实坐标的共轭频率须成对相加，$N$ 偶数时自共轭的频率只有一个实方向，其 Gaussian 期望合成 (7) 的 $D_{N,d}$。$Nd\mid m$ 时两个分母正则常数均为 $1/2$，其余标量项只在 $m=Nk,\ d\nmid k$ 时需要另计。因括号内已无负次，$h_m$ 的 $z$ 导数不参与。余下非共振项逐个在中心取值，得到 (8)。

在固定闭多圆盘 $|x_i|\le r<1$，$d$ 固定且 $N$ 充分大时，
\[
 C_{N,d}=1+O_{r,d}(N r^N),\qquad
 D_{N,d}=
     \prod_{k\ge1}\frac{1-X^{dk}}{\prod_i(1-x_i^{dk})}
             \big(1+O_{r,d}(N r^{dN/2})\big).                   \tag{9}
\]
由 $|u_{dk}|\le C_r r^{dk}$，$1-u_{dk}=\prod_i(1-x_i^{dk})/(1-X^{dk})$ 一致远离零，配对 $r'$ 与 $N-r'$ 后逐因子比较即得。自共轭频率如有只给同阶尾项。对 $N$ 充分大时所有因子均可沿从原点出发的路径延拓到此多圆盘。尤其 $p=1$ 处任何固定 $O(N^2)$ 电荷的 $\mathcal P_N$ 系数均只有次指数上界，因 (9) 后可把固定半径趋至一。此处对一个角势求值会混合全部角荷及其符号，不能据此判断 $s_-$。
