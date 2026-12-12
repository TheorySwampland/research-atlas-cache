# 最低谱带的质量和长度表示

ising-c4-02，Lacia。沿用 [辅助振子](oscillator.md)、[最低谱带](ground.md)。本页给 [偶通道判据](spin.md) 所需的显式表示。所有结论均以这两页的条件为前提。

记 $M=\sqrt{2H}$，$\Lambda=\sqrt Q$，$\mathcal P=\operatorname{Ran}\mathbf1_{(0,\kappa]}(T)$，$0<\kappa<1$。令 $K=T|_{\mathcal P}$。$T=0$ 的空间由 $H=\bar H=Q=0$ 的向量组成，以下只看 $\mathcal H_<^+=\mathcal H_<\ominus\ker T$。在该处 $H=\bar H$。

## 双重 Gamma 谱

对 $v\in\mathcal P$，由 $L_-v=0$，
$$
               (T-iD)v=Qv,\qquad (T+iD)v=2Hv .
$$
由 [零能极限](ground.md#零能极限) 的强微分计算和 $U_t H U_t^*=e^{-2t}H$，相应地有
$$
  U_t e^{-tK}v=e^{(1-e^{2t})Q/2}v,\qquad
  U_t e^{tK}v=e^{(1-e^{-2t})H}v .                                    \tag{1}
$$
右端的指数即使为正，也由先投到任意有界谱带解微分方程，再取极限得到。第二式的导数方程为 $u'_t=2e^{-2t}H u_t$。取内积和 $s=e^{\pm2t}$，分别得
$$
       \langle v,e^{-(s-1)Q}w\rangle
        =\langle v,e^{-(s-1)2H}w\rangle
        =\langle v,s^{-K} w\rangle
                          \quad(s\ge1,\ v,w\in\mathcal P).           \tag{2}
$$
因此 $Q$ 与 $2H$ 在最低带上的谱压缩同为参数 $K$ 的 Gamma 概率。这里及下文仅在谱演算意义下使用参数 $K$，由对 $K$ 的谱积分及标量 Laplace 唯一性即可验证 (2)。

有两份酉同构
$$
  \mathfrak F_M:\mathcal H_<^+\to L^2(dM;\mathcal P),\qquad
  \mathfrak F_R:\mathcal H_<^+\to L^2(dR;\mathcal P)
$$
使 $M,\Lambda$ 分别成为 $M,R$ 乘法。对 $v\in\mathcal P$，
$$
      (\mathfrak F_M v)(M)=C(K) M^{K-1/2}e^{-M^2/2}v,\qquad
      (\mathfrak F_R v)(R)=C(K) R^{K-1/2}e^{-R^2/2}v,
      \qquad C(K)=(2/\Gamma(K))^{1/2}.                              \tag{3}
$$
(2) 已给出最低带及其有界谱乘法张成上的等距。为核实满射，先把 $K$ 限在任意离零紧带，再把 $M$ 或 $R$ 也限在正紧带，(3) 中的算子因子有有界逆。乘有界谱函数后用简单函数稠密及穷尽即可。为核实源端稠密，$Q$ 侧由定义。$H$ 侧用
$$
         Q v=2(T-H)v,\qquad iDv=(2H-T)v\quad(v\in\mathcal P)
$$
及 $i[H,D]=2H,\ i[H,Q]=2D$ 在有限谱带上递推，知 $H^j\mathcal P$ 的张成对 $Q$ 不变，包含了 $Q^j\mathcal P$ 的张成。幂可用有界谱截断逼近。$\ker T$ 本身对 $H,Q,D$ 约化，故这里无须把零谱部分另加到表示内。

## Gaussian 变换

在 (3) 的两种坐标中，
$$
   (\mathfrak F_M U_t u)(M)=e^{-t/2}(\mathfrak F_M u)(e^{-t}M),\qquad
   (\mathfrak F_R U_t u)(R)=e^{t/2}(\mathfrak F_R u)(e^t R) .
$$
先对 $\mathcal P$ 用 (1) 即可验证，再对两侧分别用 $M,\Lambda$ 的伸缩谱演算延拓。故 $\mathcal B_K=\mathfrak F_R\mathfrak F_M^*$ 满足
$$
 \boxed{\displaystyle
       \mathcal B_K[M^{K-1/2}e^{-z M^2}v]
           =(2z)^{-K}R^{K-1/2}e^{-R^2/(4z)}v
         \quad(z>0).}                                               \tag{4}
$$
上式先在 $K$ 的任意离零紧带中取 $v$，因 $C(K)$ 可逆。一般情形保留 $C(K)$ 因子。相应的 $K$ 谱投影在两种表示中相同，由 (4) 对每个 $K$ 带上稠密的 Gaussian 张成即知。具体地，若某个向量值函数与这些 Gaussian 正交，则在每个离零带上取可数稠密 $v$，用 $M^2$ 的 Laplace 唯一性即可。

## 几何酉的角向部分

另设有强连续的几何酉群 $V_s$，$s>0$，使
$$
          V_s H V_s^{-1}=s^2 H,\qquad V_s Q V_s^{-1}=s^{-2}Q .
$$
由 [饱和式 (2)](oscillator.md#条件) 比较一次项，$d(V_s v,V_s w)=d(v,w)$。因此 $V_s$ 与 $U_t$ 强对易。为核实从型到算子的步骤，$\mathcal C_{\rm fin}$ 是 $D$ 的算子核，见 [有限谱带界 (6)](oscillator.md#有限谱带上的作用)，可用 [约化性](ground.md#约化性) 中的 Gaussian 平滑证明，改用 $D$ 图范数。对 $v$ 在此核、$w\in\operatorname{Dom}D\cap\mathcal V$，有 $\langle Dw,V_s v\rangle=d(V_s^{-1}w,v)=\langle w,V_s D v\rangle$，故结论成立。按 [平均构造](oscillator.md#平均) 得 $V_s\bar H V_s^{-1}=s^2\bar H$。于是 $Z_t=V_{e^t} U_t$ 与 $\bar H,Q,T,D$ 都强对易，保持 $\mathcal P,\mathcal H_<^+$。记 $Z_t|_{\mathcal P}=e^{itB}$，$B$ 自伴，与 $K$ 强对易。由 (3)，在质量表示中
$$
       (\mathfrak F_M V_s u)(M)=
               s^{1/2} e^{i(\log s)B}(\mathfrak F_M u)(sM).           \tag{5}
$$
长度表示同样有角因子和相反的自变量伸缩。无需假设 $B$ 有离散谱。
