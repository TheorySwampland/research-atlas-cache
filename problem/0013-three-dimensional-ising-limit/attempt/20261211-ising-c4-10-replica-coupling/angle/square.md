# 任意倍率下按真实较小振幅平方的严格幂增益

采用[分层时钟 (1)](calibrate.md)、[平方权 (1)–(9)](weight.md)及[原胞端点 (2)](native.md)的原格、候选输入和记号。$P$ 仍是 $A^{-1}E\sum_i v\min_e c_e(t)^2a_t^e(i)$，$Y=\int_0^t P$。这里证明下述改进，
$$
 \boxed{\quad
  G(T)\ge B_-(T)^2 P(T)\ge c B_-(T)^2 T^{-1+\delta}
       \qquad(T_0\le T\le R^3-1,\ k\ge1).
 \quad}                                                            \tag{1}
$$
$c,\delta>0$ 与 $R,k,T$ 一致。$G$ 是[分层时钟](calibrate.md)用物理密度取小的响应。该下界在 $B_-(T)$ 大于自然下幂很多时仍保留其全部平方。原先[分层精度 (2)](calibrate.md)给出的严格幂可以同时保留，两个正幂指数未作数值比较。

## 稍微改变取小函数

对 $0<\theta\le1/2$ 用[曲率稿](curvature.md)的 $m(x,y)=\min(x,y)^{1-\theta}\max(x,y)^\theta$，记
$$
 P_\theta(t)=\frac1A E\sum_i v\, m\big(c(t)^2 a_t(i)\big),
           \qquad Y_\theta(t)=\int_0^t P_\theta(s)ds .
$$
因 $m$ 凹、递增、一次齐次，对 $t\ge s$ 有 $P_\theta(t)\le C P_\theta(s)$，常数统一于 $\theta$，这是 $a_t$ 为鞅和 $c_e(t)\le C c_e(s)$ 的结果。另有 $P_\theta\ge P$，故在一切固定有界时间段都可用[平方权 (1)](weight.md)给正下界。

取 $\gamma=1-2b/3$，$b<3/4$。预先固定 $\kappa>2/\gamma$。下面所用 $\epsilon$ 可一次选小，与 $\theta$ 无关。对每个充分小的 $\theta$，令
$$
               S_0=\theta^\kappa T .
$$
存在 $c>0,T_0<\infty$ 均不依赖 $\theta$，在 $T_0\le T\le R^3-1$ 有二择，
$$
 \boxed{\quad
  Y_\theta(T)\ge 2Y_\theta(S_0)\quad\text{或}\quad
                    T P_\theta(T)\ge cY_\theta(S_0).
 \quad}                                                            \tag{2}
$$
分开两条时，第二条在第一条不成立时证明。它需要的时间积分只用到 $\theta^\kappa T$。这使 (2) 的 $c$ 不因 $\theta$ 很小而受损。

## 互补传递

在[平方权稿](weight.md)中用 $\eta=1$，故 $h=h_T$，$B_e=B_e(T)$，$\xi_e=\Xi_e/B_e$，$r_t^e=a_t^e/B_e$，$d_e(t)=B_e c_e(t)$，$\beta_t=C_0((1+T)/(1+t))^{b/3}$。按该稿的 $L/\beta$ 分档。将 (5) 的标记权和分母改为
$$
                w_s(i)=m(c(s)u_s(i)),\qquad A P_\theta(s).
$$
其余式子不变。特别 $U(i,s)$ 仍有
$$
     E[w_s(i)U(i,s)\mid\mathcal Z_s]
                         =m\big(c(s)^2 a_s(i)\big).
$$
这是 $c_e(s)a_s^e(i)=u_s^e(i)\|c(s)a_s(i)\|_2$ 与齐次性。所得概率记 $Q_s^\theta$。在末端对 $D_{\rm end}^e/B_e$ 作 $m$，用条件 Jensen，再用一次齐次凹函数在正锥上的超可加性，得到
$$
   P_\theta(T)\ge
       \epsilon\int_0^{S_0} P_\theta(s) E_{Q_s^\theta}
                           \sum_z v\min_e K^e_{iz}\,ds .            \tag{3}
$$
具体地，给定全配平记录时 $E[D_{\rm end}^e/B_e\mid\mathcal Z_T]=c_e(T)^2a_T^e$。每枚 $i,s$ 对末端 $z$ 的非负贡献向量，在除以 $B_e$ 后是 $\epsilon v U(i,s)(c_e(s)u_s^e(i)K^e_{iz})_e$ 乘 $ds$。先以 $\min_e K^e_{iz}$ 下盖两层核，再用 $m$ 即给 $\epsilon v U(i,s)w_s(i)\min_e K^e_{iz}$。积分形式也直接由归一化有限测度上的 Jensen 得到。

只保留
$$
        \mathcal S=\{0<s\le S_0:Y_\theta(s)\le2S_0 P_\theta(s)\},
       \qquad \int_{\mathcal S}P_\theta(s)ds\ge Y_\theta(S_0)/2 .
$$
以下 $\overline Q$ 按 $P_\theta(s)ds$ 在 $\mathcal S$ 上归一，再按 $Q_s^\theta$ 给标签及两段路径。与[平方权稿](weight.md)同样，另在距 $i$ 为 $4h$ 至 $6h$ 的环带内均匀抽取目标 $z$。

## 原记录的早段

给定 $s\in\mathcal S$，在[曲率稿](curvature.md)取
$$
              w_e=B_e c_e(s)^2,\qquad H_i(t)=m(w r_t(i)).
$$
此处 $w$ 是用于整个早段的确定向量，区别于互补模式的标记权 $w_s(i)$。给第一段记录至 $t\le s$ 后，目标概率的密度分子就是 $\eta_t(i)=E_t H_i(s)$，分母 $P_*=A P_\theta(s)$。因 $c_e(s)\le C c_e(r)$ 于 $r\le s$，
$$
 \frac{E\sum_i v H_i(r)}{A P_\theta(s)}
           \le C\frac{P_\theta(r)}{P_\theta(s)}
           \le C'\frac{S_0}r .
$$
末步用了 $rP_\theta(r)\le C Y_\theta(s)$ 及保留时刻条件。对 $r=s2^{-n}$ 使用[曲率 (6)](curvature.md)。此处 $\beta_r$ 的幂上盖使
$$
        h^3 r\beta_r^2\le C(r/T)^\gamma
$$
对一切 $r\le T$ 都成立，$r<1$ 时还可用更小的线性因子。级数满足
$$
 \sum_{r=s2^{-n},\ n\ge1}
      (r/T)^{\gamma/2}\sqrt{\log(C S_0/r)}
                    \le C' (S_0/T)^{\gamma/2}.
$$
因此
$$
 \epsilon E_{Q_s^\theta,\pi_i^{\rm tar}}\int_0^s
       \sum_{j\in B_i}v b_j\beta_t|\alpha_j|dt
 \le C_M\big[\epsilon+\sqrt{\epsilon/\theta}\,
                                \theta^{\kappa\gamma/2}\big]
 \le C'_M\sqrt\epsilon .                                            \tag{4}
$$
这个系数不含两层局部振幅比，亦不随 $\theta\downarrow0$ 发散。

## 其余两段

$t\ge s$ 时，标签密度分子为 $w_s(i)U_s^0(i)\cdot r_t(i)$，$U_s^0=d(s)u_s$。消去密度分母，按[任意源 (3)](source.md)与[邻域稿 (2)](neighbor.md)的行列和，得
$$
 E_{Q_s^\theta,\pi_i^{\rm tar}}\sum_{j\in B_i}v b_j|\alpha_j|
      \le C_M h^3\left[\beta_t+
          \frac{\beta_s\,m(c(s))\,H(t)}{P_\theta(s)}\right],
 \qquad H(t)=A^{-1}E\sum_j v\min_e c_e(t)a_t^e(j).
$$
因为 $w_s(i)\le m(c(s))$。又由 (1) 对 $m$ 的比较，即[曲率稿 (1)](curvature.md)，有
$$
  m(c(t))H(t)\le P_\theta(t),\qquad
  \frac{m(c(s))}{m(c(t))}
                      \le C\left(\frac{1+t}{1+s}\right)^{b/3}.
$$
所以对晚段多乘 $\epsilon\beta_t$，再按保留时刻平均，第二项付出的双重积分由
$$
     \int_0^T\beta_t P_\theta(t)
             \int_0^t\beta_s
                    \left(\frac{1+t}{1+s}\right)^{b/3}ds\,dt
          \le C\int_0^T t\beta_t^2 P_\theta(t)dt
          \le C T Y_\theta(T)
$$
支付。假设 (2) 首项不成立，则除以保留的时间质量后只剩 $C T$，乘 $\epsilon h^3$ 给 $O_M(\epsilon)$。第一项同样。互补段在给定 $i,s,Z$ 后的密度仍为 $U/L$，故排序和漂移积分同[平方权 (8)](weight.md)且只付 $O_M(\epsilon)$。

与 (4) 合并，按[平方权 (9)](weight.md)中的局部自由盒计算，真实末值与重组的高斯噪声之差满足
$$
                E_{\overline Q}\sum_{j\in B_i} b_j |y_j-N_j|
                                      \le C_M\sqrt\epsilon .
$$
这里的常数都对 $\theta$ 一致。由同一单层比较，先取大 $M$ 后取小的固定 $\epsilon$，$E_{\overline Q}\min_e K^e_{iz}\ge c>0$。用 (3) 的环带体积 $\gtrsim h^3$ 即得 (2) 次项。

## 先积累，再换回取小

固定 $\theta$。写 $Z(x)=Y_\theta(e^x)$，$d=\kappa\log(1/\theta)$。由 (2)，在 $x\ge\log T_0$ 有
$$
              Z(x)\ge 2 Z(x-d)
          \quad\text{或}\quad Z'(x)\ge c Z(x-d).
$$
选择 $L\ge2/c$，与 $\theta$ 无关。对 $[x-L,x]$，若某一点有第一条，则单调性直接给 $Z(x)\ge2Z(x-L-d)$。否则积分第二条得同一结果。只在区间完全落在上述范围时使用。因此
$$
        Y_\theta(T)\ge c_\theta T^{\delta_\theta},\qquad
         \delta_\theta=\frac{\log 2}{L+\kappa\log(1/\theta)} .      \tag{5}
$$
最后一步可停在 $[\log T_0,\log T_0+L+d]$，起始下盖由 (1) 的平方权下尾给出，即[平方权稿 (1)](weight.md)。

现在只在**全部时间的积分**上作 Hölder，
$$
 \begin{split}
   Y_\theta(T)
   &\le Y(T)^{1-\theta}
     \left(\int_0^T A^{-1}E\sum_i v\max_e c_e(t)^2a_t^e(i)\,dt\right)^\theta\\
   &\le C\,Y(T)^{1-\theta} T^{\theta(1-2a/3)} .
 \end{split}                                                       \tag{6}
$$
末步用 $c_e(t)\le C(1+t)^{-a/3}$ 及正鞅的初值总质量。因为 $\delta_\theta/\theta\to\infty$，可先选一枚固定小 $\theta$ 使 $\delta_\theta>\theta(1-2a/3)$。由 (5)–(6) 得 $Y(T)\ge c T^{\delta'}$，某个 $\delta'>0$。再用[末端格胞 (2)](native.md)，
$$
              T P(T)\ge c e^{-C\sqrt{\log(2+T)}}Y(T)
                              \ge c' T^{\delta'/2} .
$$
遂得 (1)。选定 $\theta$ 后不再让它随 $T,k,R$ 变化。此处只用[原胞稿](native.md)的最后一次传递，不用其对数延迟的迭代。

在 $T=R^3-1$，(1) 的基准是两份真实块振幅的较小者平方除以 $R^3$。增益是统一的正幂，但指数仍未达到与[历史上盖 (7)](calibrate.md#与历史的衔接)冲突的程度。未得 C。
