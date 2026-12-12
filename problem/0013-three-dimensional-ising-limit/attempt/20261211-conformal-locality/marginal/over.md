# 横向频率超过磁质量尺度时的单磁读数

沿用[重原子 (1)](heavy.md)和[固定内部向量 (1)](escape.md)的候选前提。特别假设一枚实际切线的内部线段缺陷非零，且在相应的同号位置窗上有
$$
                   A(d)\le C d^a,\qquad 4\delta<a\le1,
                     \qquad\delta=\beta-1/2 .
$$
若上盖中的幂大于一可先降到一。这不是已经得到的物理上盖。下列结论不用任何等虚度系数前提。

## 结论

仍记 $v=\int\overline j\,T\psi$ 为[固定内部输出](escape.md#一份固定内部向量)，$W_*=\sup_x\mu(\{x\})$。则对 $1/2+a/4<p\le1$，
$$
  \boxed{\qquad
         \|\mathbf1_{\Lambda\le h}(1-W_*)^p v\|
                                      \le C_p h^{a/2-\delta}.
     \qquad}                                                        \tag{1}
$$
这份上盖计算未归一的普通输出范数。取任一实偶 Schwartz 函数 $F$，或 $F(t)=(1+t^2)^{-j}$，$j$ 为固定正整数。对
$$
     0\le\gamma<\frac{a/2-2\delta}{1+a/2}
$$
有某个 $\epsilon>0$ 使
$$
 \boxed{\quad
   \sup_{|K|\le h^{-1-\gamma}}
     \big|\langle\mu(\cos(Kx))J[F(hN)],v\rangle
                   -F(0)\langle J1,v\rangle\big|
                                 \le C_F h^\epsilon .
 \quad}                                                             \tag{2}
$$
其中 $N$ 是磁质量。特别在 $a=1$ 时可用任意 $\gamma<(1-4\delta)/3$。若将 $v$ 换为内部横反射偶部 $v_+=(v+\mathfrak r v)/2$，(2) 的余弦可以换成 $e^{iKx}$。这是因为横反射保持标量磁波且把指数中的 $K$ 换成 $-K$。未对一般 $v$ 的正弦项给同一结论。

还可在 (2) 中把一枚余弦换成
$$
                      \prod_{l=1}^n \mu(f_l(K_l x)),
                     \qquad |K_l|\le h^{-1-\gamma},
$$
其中 $n$ 固定，$|f_l|\le C$，$|f_l(z)-1|\le C\min(1,z^2)$。例如可单用 $2e^{iz}-e^{2iz}$。这一步也是对未作横反射的 $v$。只有在需要用一枚单指数时才取偶部。

## 原子以外的质量

先在 $u_*=T\psi$ 上用[重原子稿](heavy.md#环带和重原子)的输出盒 $Q$。写 $Q_h=Q\cap\{\Lambda'\le h\}$。对二幂 $d\le1$、$P'_d=P_d(p')$，由 $k(z)\le z^2$ 得
$$
                   P'_d\le \min(1,\,2h^2/d^2)
                             \quad\text{在 }Q_h .
$$
在每一段 $t\le P_d'<2t$，$t$ 为不超过一的二幂，用重原子稿 (1) 得
$$
    \|\mathbf1_{\{Q_h,\ t\le P'_d<2t\}}(P'_d)^p u_*\|
                \le C d^{a/2-\delta}t^{p-(1+\delta)/2}.
$$
因为 $p>(1+\delta)/2$，先对 $t$ 相加得
$$
     \|\mathbf1_{Q_h}(P_d')^p u_*\|
         \le C d^{a/2-\delta}
                       \min(1,(h/d)^{2p-1-\delta}).
                                                                    \tag{3}
$$
再对 $d\le h$ 与 $d>h$ 分别求和。第二段的 $d$ 幂是 $1+a/2-2p<0$，故总和至多 $C_p h^{a/2-\delta}$。

在 $Q_h$，两次取样有一次落在 $\theta$ 平台外或两位置距离大于一的概率都是 $O(h^2)$。对于距离介于零与一的两样本，在某个 $d\le1$ 的核 $k((x-z)/d)$ 上有共同正下界。于是
$$
                  1-W_*\le 1-\sum_x p'(\{x\})^2
                          \le C h^2+C\sum_{d\le1} P'_d .
$$
取 $p$ 次幂后用次可加性，(3) 给出 (1) 在 $u_*$ 上的版本。$v$ 由固定外窗收缩得到，因为 $W_*$ 和 $\Lambda$ 对横平移不变，Cauchy 即给 (1)。

## 从位置样本到磁波

在 $\Lambda\le r,\ W_*>1/2$ 时，最大原子的位置 $x_*$ 满足
$$
       |x_*|^2\le \Lambda^2(1-W_*)/W_* .
$$
这是质心约束与其余部分二阶矩的 Cauchy。对前述任一 $f_l$，分别计算该原子与剩余质量，得到
$$
        |1-\mu(f_l(K_l x))|
             \le C_p (1+|K_l|r)^{2p}(1-W_*)^p .
$$
在 $W_*\le1/2$ 时由有界性也成立。展开有限乘积差并用 (1) 给
$$
       \left\|\mathbf1_{\Lambda\le r}
                    \left(1-\prod_l\mu(f_l(K_l x))\right)v\right\|
            \le C_p(1+\max_l|K_l|r)^{2p} r^{a/2-\delta} .           \tag{4}
$$
这也解释为什么一般的未对称指数不能直接代入。重原子造成的相位只有一次小量，质心允许极轻的远端质量补偿它的位置。

将 $J[F(hN)]$ 按余弦原像在 $t$ 的二幂段分片。首段长度至多 $C h$，其余至多 $C 2^i h$；第 $i$ 段的普通范数至多 $C_b 2^{-ib}m(h)$，任意固定 $b$ 均可。对于极点见[余弦分段 (4)](probe.md#极点的余弦原像)，对于 Schwartz 函数用相同的两次分部及迅降，再用[单磁长度支撑 (2)](../light/scalar.md#长度支撑)。超出 (4) 所用固定小盒的部分用普通范数给任意幂小量。其余在 (4) 取 $r=C 2^i h$ 后求和，换掉调制的总费用至多
$$
                        C_{p,F}h^{a/2-2\delta-2p\gamma}.
$$
可取 $p>1/2+a/4$ 使指数严格正。最后选 $\delta<s<1-\beta$，有
$$
       \|(1+M)^{-s}(J[F(hN)]-F(0)J1)\|
                                       \le C_{F,s}h^{s-\delta},
$$
以 $|F(t)-F(0)|\le C_F\min(1,t^2)$ 和磁质量累计上盖按二幂带求和。因 $v\in\operatorname{Dom}M^s$，证得 (2)。

## 一枚靠近质心的固定形状

取任意偶实光滑函数 $f$ 满足 $0\le f\le1$，在 $[-1/2,1/2]$ 为一且支于 $[-1,1]$。由 (4) 的证明，在上述 $\gamma$ 范围内，
$$
          \langle\mu(f(x/h^{1+\gamma}))J[F(hN)],v\rangle
                    =F(0)\langle J1,v\rangle+O(h^\epsilon).
$$
若 $F(0)\ne0$，右边的极限非零。这里使用比磁长度 $h$ 严格更窄的窗。单凭[高横频磁压缩](strong.md)的强趋零不能令左侧消失，因磁输入和频率在一起变化，且 $v$ 没有投回磁子空间。
