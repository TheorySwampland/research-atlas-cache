# 近对数频率上的低质量纪录

本端 ising-07，Lacia。基于[输入频率纪录 (1)–(6)](moment.md)同一候选前提，改用一份准解析边界以内的权。保持该稿的 $A_q,\Phi,X,P_L,U_q,D_{X,q},e_s,m_X,\eta$ 及 $N$ 以外的记号。令 $\epsilon>0$ 任意固定，
$$
       \omega(t)=\frac{t}{\log^{1+\epsilon}(e+t)},\qquad t\ge0,
        \qquad W(s)=e^{\omega(|s|)} .
$$
若需单调，可只在大 $t$ 以后保留此式，在初段取一份连续非减修改；所有结论不受固定有界因子影响。

## 结论

记
$$
    R_W(q)=\sup_{X,s} W(s)^{-1}\|P_1D_{X,q}(e_s)\|,\qquad
    B_W(q)=\sup_{1\le p\le q}(p/q)^\eta R_W(p).
$$
有下列两种情形。

* 若 $q^\eta B_W(q)$ 有界，则对任意固定光滑函数 $f$，只要它在 $[0,1]$ 上有一份实或复紧支光滑延拓 $\tilde f$，满足 $\int W(s)|\widehat{\tilde f}(s)|ds<\infty$，便有 $\sup_X\|P_1D_{X,q}(f)\|=O_f(q^{-\eta})$。包括任意一枚在 $[0,1]$ 邻域内全纯的函数。
* 否则对上述全部固定 $f$，
$$
          \boxed{\quad
           \sup_X\|P_1D_{X,q}(f)\|=o_f(B_W(q)).
             \quad}                                                 \tag{1}
$$
特别对于任意趋于无穷的 $q$ 及满足
$$
         W(s_q)^{-1}\|P_1D_{X_q,q}(e_{s_q})\|\ge B_W(q)/4
$$
的列，必有
$$
         \boxed{\quad 1\ll |s_q|
                \le C_\epsilon\log q\,(\log\log q)^{1+\epsilon}.
              \quad}                                                \tag{2}
$$
这里 $1\ll |s_q|$ 专指 $|s_q|\to\infty$。证明不使用任何固定阶纪录常数随阶数的控制。若用 $e^{C\omega}$ 替代 $W$，$C>0$ 任意固定，仍同样成立，(2) 右端的倍率可随 $C$ 减小。

也可取
$$
  \omega_*(t)=\frac{t}{\log(e+t)\,(\log\log(e^e+t))^{1+\epsilon}},
$$
将 (2) 的右端改为 $C_\epsilon\log q\,\log\log q\,(\log\log\log q)^{1+\epsilon}$。以下只写第一份权并说明修改。结论是在全内部低质量纪录中压缩必须查验的输入频率范围；没有把 (1) 的相对余量改成已知绝对幂。

## 延拓测试

令 $a_j=c/(j\log^{1+\epsilon} (e+j))$，$j\ge1$，$c>0$ 使 $\sum a_j$ 小于给定长度。以 $a_j$ 为区间半宽的均匀概率卷积到无穷，得到紧支概率 $\rho_c$。其 Fourier 变换为 $\prod_j \operatorname{sinc}(a_j s)$。当 $|s|$ 足够大时，至少有 $c' \omega(|s|)$ 个因子满足 $a_j |s|\ge2$，只须取 $j\le c'\omega(|s|)$ 且 $c'$ 充分小。故有指数下降并且反演给出光滑密度。为得到**任意大**的下降倍率，无需增加支撑。具体取 $n$ 份参数 $c/n$ 的同类卷积时，上述粗计数并不增加倍率。应当在固定支撑内改慢序列的对数损失，取
$$
              a_j=\frac{c}{j\log^{1+\epsilon/2}(e+j)} .
$$
这时 $\widehat\rho_c$ 的下降为 $C e^{-c' |s|/\log^{1+\epsilon/2}(e+|s|)}$，足以吸收任意固定倍数的 $\omega$ 及全部固定次幂。等价的导数上盖由把前 $k$ 次导数分别落在前 $k$ 枚区间概率上得到，
$$
         \|\rho_c^{(k)}\|_1\le
           \prod_{j=1}^k a_j^{-1}
                \le C^k k!\log^{(1+\epsilon/2)k}(e+k).
$$
用一枚稍大的区间指示与该概率卷积得到所需平顶窗，在 $[0,1]$ 邻域恒一且支在任一预定稍大区间内。与该支撑邻域上的全纯函数相乘时，Cauchy 与 Leibniz 公式仅改变 $C$。对 Fourier 积分分部 $k\asymp |s|/\log^{1+\epsilon/2}(e+|s|)$ 次，倍率取足够小，便得同类下降。特别对 $u\mapsto e_s(u)$ 及 $s$ 导数，$s$ 在固定紧段内时这些费用一致。第二份权只须将 $a_j$ 分母换为 $j\log(e+j)(\log\log(e^e+j))^{1+\epsilon/2}$，同一计数或分部估计适用。

## 使用的次序

对第二种情形，令 $r_i=B_W(q_i)$，则 $q_i^\eta r_i\to\infty$。按[纪录稿 (4)](moment.md#纪录对全部输出带的上盖)的换单位，右端原来的 $ (1+|s|)^N$ 逐处改为 $W(s)$ 即可。为了先对固定的 $e_s$ 证明 (1)，取上一节的延拓；在[纪录稿 (5)](moment.md#大长度先由纪录支付)的证明中，因 $\widehat{\tilde f}(tb)W(tb)$ 随 $|tb|\to\infty$ 任意幂下降，完全相同的 $O(T^{-1})$ 尾估计成立。由该稿 (6) 及末节，归一低带余量对每个固定 $s$ 趋零，且在 $s$ 紧段上一致。于是对满足本页条件的全部固定 $f$ 用一次支配收敛即得 (1)。这里一般 $f$ 只在最后这一步出现。第一种情形只须用 Fourier 反演。

(2) 的上端由 $W(s_q)\le C q^{\beta-1/2+\eta}$ 反演，下端由固定紧段一致趋零得到。若另选任意 $W_1$ 满足 $W_1\ge W$ 且 $W(s)/W_1(s)\to0$，还有 $R_{W_1}(q)=o(B_W(q))$。这个单步比较在无界纪录情形并不能反复无代价地使用。

**停止条件**　不将权直接取为 $e^{c|s|}$。对非零紧支光滑 $\tilde f$，若 $\int e^{c|s|}|\widehat{\tilde f}(s)|ds$ 有限，则由 Fourier 反演在条带内全纯，开区间上为零迫其恒零。要到纯对数上界须补一种不要求此类延拓的机制。
