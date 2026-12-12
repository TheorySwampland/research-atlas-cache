# 高角阶磁系数上的速度下盖

采用[角系数 (1)–(6)](ladder.md)的逐切线前提与记号，保留逐门槛有限时间轴宽，另用 12 [定向比较 (1)–(2)][compare]的候选前提。$Z=\sqrt P$，$E$ 是物理能量，$D=(D_1,D_2)$ 是两根推进对 $\log P$ 的速度，$(V_0,\mathbf V)$ 是物理能量动量对 $Z$ 的二次项。五者与 $Z$、彼此都强对易。

## 结论

<!-- dag
id: mirror-angular-speed
claim: 固定实际切线，保留共同带的逐门槛有限时间轴宽。对最高角磁系数的谱测度除以比较 Kelvin 的相应密度，在任何正紧长度段上，从第 1 阶到第 n 阶的能量速度偏差 1−4V_0 的总量至多为 n 的 3δ 次幂乘常数，δ 为磁维数减半。推进速度模与一的偏差也有此上盖。没有传回低阶。
use: [mirror-angular-ladder, ../../20261212-ising-12-scale-flow/combination.md#定向比较]
-->

置 $t=\log r$，
$$
  \begin{aligned}
    a_j(t)&=\frac{N_j(e^t)}{n_j e^{p_j t}},\\
    dU_j(t)&=\frac{dN_j(e^t)}{p_j n_j e^{p_j t}},
            \qquad dW_j(t)=\frac{4\,dA_j(e^t)}{p_j n_j e^{p_j t}} .
  \end{aligned}
$$
这里 $N_j(r)=\|C_j(r)\|^2$，$A_j(r)=\langle C_j(r),V_0 C_j(r)\rangle$。
于是 $0\le dW_j\le dU_j$，且
$$
     dU_j=a_j(t)\,dt+p_j^{-1} da_j(t),\qquad
       1\le a_j(t)\le C_I(j+1)^{3\delta}\quad(t\in I)
                                                               \tag{1}
$$
对每个实紧区间 $I$ 成立，$0<\delta=d-1/2<1/4$。注意 $dU_j$ 没有逐集合的 Lebesgue 下盖假设。

则对任一长度为正的紧区间 $I$ 及 $n\ge1$，
$$
 \boxed{\quad
         \sum_{j=1}^n (U_j-W_j)(I)\ \le C_I n^{3\delta},
              \qquad
         \sum_{j=1}^n U_j(I)\ge c_I n
                              \quad(n\text{ 充分大}).\quad}          \tag{2}
$$
第一式是按 $dU_j$ 的真实谱量读 $1-4V_0$。将这个偏差换成
$$
      1-|D|^2,\qquad |D-4\mathbf V|,\qquad
               4\sqrt{V_0^2-|\mathbf V|^2}
$$
均成立。确实以 $u=4V_0,\ v=4\mathbf V,\ m=4\sqrt{V_0^2-|\mathbf V|^2}$，用 12 [比较式 (2)][compare] 有
$|D-v|^2+m^2\le(1-u)^2$，故 $|D|\ge |v|-(1-u)\ge 3u-2$。常数无需随阶数变化。

这只给高角阶平均取等。低阶可以保留总量有限的误差，其他谱重数也未估计。

## 同一半径内外两份测试

固定阶数 $j\ge1$，置
$$
       p=p_j=2(a+2j),\qquad k=p+2,\qquad p_{j+1}=p+4,\qquad R=e^t .
$$
取非负的实 $f,g$，都在充分大处为零，指定导数
$$
         g'(s)=-s\,\mathbf1_{R/e<s<R},\qquad
         f'(s)=-\frac{k R^k}{1-e^{-k}}s^{-k-1}\,
                                          \mathbf1_{R<s<eR}.
$$
所以 $f$ 在 $[0,R]$ 上为一。对几乎处处的 $t$，可将这两份测试用于[角系数 (6)](ladder.md)。具体地，先把导数截在上述开区间内部，平滑逼近，保持导数互相分离，向右积分，令 $f$ 的总降幅为一。端点处无相应测度的原子即可取极限，每个 $j$ 只需除去可数个 $t$。在零附近测试为常数，已在该稿处理。

对任一测度 $d\mu$ 写
$$
       L_k\mu(t)=\int_{t-1}^t
             \frac{k e^{-k(t-s)}}{1-e^{-k}}\,d\mu(s),\qquad
       R_k\mu(t)=\int_t^{t+1}
             \frac{k e^{-k(s-t)}}{1-e^{-k}}\,d\mu(s).
$$
对函数用相应密度。分部积分和换元给
$$
 \begin{aligned}
      \int g\,dN_j
           &=n_j R^k\frac{1-e^{-k}}k L_k a_j(t),\\
      \int |g'|^2\,dA_j
           &=\frac{p n_j}4 R^k\frac{1-e^{-k}}k L_k W_j(t),\\
      \int |f'|^2\,dA_{j+1}
           &=\frac{(p+4)n_{j+1}}4 R^k\frac{k}{1-e^{-k}}
                                         R_k W_{j+1}(t).
 \end{aligned}
$$
由相邻阶动量配对的 Cauchy 界及几何平均至多算术平均，
$$
    \boxed{\qquad
       2 b_j L_k a_j(t)\le L_k W_j(t)+R_k W_{j+1}(t),\qquad
       b_j=(1-e^{-k})\sqrt{\frac{\nu_{j+1}}{\nu_j}} .
        \qquad}                                                     \tag{3}
$$
关键系数来自
$$
     \frac{4\sqrt{n_j/n_{j+1}}}{k\sqrt{p(p+4)}}
              =\sqrt{\frac{\nu_{j+1}}{\nu_j}}
              =\sqrt{\frac{j+1}{j+1+\delta}} .
$$
故 $1-b_j=O(1/j)$。没有用 $N_j$ 齐次或绝对连续。

## 消去相邻两阶的总量

取非负光滑紧支 $\phi$，记 $U_j[\phi]=\int\phi\,dU_j$ 等。由 (1) 分部积分，
$$
        U_j[\phi]=\int\phi a_j\,dt+O_\phi(j^{3\delta-1}) .
$$
特别是 $U_j$ 和 $W_j$ 在任一固定紧段上的质量至多 $C_I j^{3\delta}$，用光滑上盖即可。将 (3) 与 $\phi$ 积分。两枚卷积核质量为一，支在长度一内，一次绝对矩至多 $C/k$，所以将卷积移到 $\phi$ 上再去掉，只损失 $O_\phi(j^{3\delta-1})$。同样可以将 $b_j$ 换成一。得到
$$
         2 U_j[\phi]\le W_j[\phi]+W_{j+1}[\phi]+C_\phi j^{3\delta-1}.
$$
于是
$$
  (U_j-W_j)[\phi]+(U_{j+1}-W_{j+1})[\phi]
       \le U_{j+1}[\phi]-U_j[\phi]+ C_\phi j^{3\delta-1}.           \tag{4}
$$
取 $\phi$ 在 $I$ 上为一，求和到 $n$ 后末端 $U_{n+1}[\phi]$ 至多 $C_\phi n^{3\delta}$，误差之和同阶，得 (2) 首式。另取支在 $I$ 内、介于零一且积分为正的 $\phi$，由 (1) 得 $U_j(I)\ge\int\phi\,dt-O_\phi(j^{3\delta-1})$，证第二式。这里真正用到 $3\delta<1$，其余地方保留原题更严的磁指数上盖。

[compare]: ../../20261212-ising-12-scale-flow/combination.md
