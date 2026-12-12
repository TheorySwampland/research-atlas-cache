# 静止角尾同时保留低质量因子

Lacia，ising-max-02。回应 t16w 的双磁端点问题。三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任意实际磁切线，增广网。使用[角零点 (1)](../front/angular.md)（Git blob a8c888c9e2fd）、[环带迭代 (1)](../pencil/feedback.md)（1f6ff1fadf9b）、[统一首项 (1)](../glancing/uniform.md)（2442d899）、[两端 (1)–(3)](../glancing/liouville.md)（c69ca9bab692）和各自的候选前提。各页均用轴距一二点为一的规范。整数 $j$ 下文表示磁预解的幂，$S$ 表带号静止自旋。

## 低带上盖

写 $Q=\Lambda^2=\mu(x^2)$，$M$ 为真实内部质量，$J_X$ 为磁嵌入，$h_X(L)=\sqrt{K_X(1/L)/L}$。取任意 $j\ge1,\ z\in K\Subset(0,\infty)$，令
$$
                  V_{R,j,z}=J_X[(m^2/R^2+z)^{-j}].
$$
$\eta>0$ 取统一首项允许的任意余幂。固定 $C_0>0$，则对每个 $0<\sigma<1/2$，
$$
 \boxed{\quad
       \big\|\mathbf1_{\{0<M\le C_0 L,\ |S|\ge l\}}
                     R^2 Q V_{R,j,z}\big\|
                 \le C h_X(L)(L/R)^\eta l^{-\sigma}
         \qquad (0<L\le R,\ l\ge1).
       \quad}                                                       \tag{1}
$$
常数对全部切线和所列变量一致，可依赖 $j,K,C_0,\sigma,\eta$。特别取 $l$ 为 $L$ 的固定正倍数（不足一时以非零自旋读），对 $1\le L\le R$，$|MS|\ge c L^2$，$M\le C_0 L$ 有
$$
       \big\|\mathbf1_{\{M\le C_0 L,\ |MS|\ge c L^2\}}
                     R^2 Q V_{R,j,z}\big\|
                 \le C (L/R)^\eta L^{-\delta_+-\epsilon}             \tag{2}
$$
对所有 $0<\epsilon<1/2-2\delta_+$。这只需 $\beta=\delta_++1/2<3/4$。对 $L>R$，同一角门槛由环带迭代 (1) 首行直接给
$C h_X(R)(R/L^2)^\sigma$。没有把 $M$ 的下端假定为谱隙。

## 两份独立的近似

换单位至 $Y=X_{1/R}$。此时 $R^2 Q$ 对应 $Q_Y$，自旋不变，$M$ 除以 $R$，磁波的范数倍率为 $h_X(R)$。记 $u=L/R\le1$，$h_X(R) h_Y(u)=h_X(L)$。下面在新单位计算，省去 $Y$。取
$$
       P=\mathbf1_{\{0<M\le C_0 u,\ |S|\ge l\}},\qquad
       v_j=J[(m^2+z)^{-j}] .
$$
因为 $P\Phi=0$，两端稿 (1) 对长度二幂片求和给
$$
              \|P w\|\le C h(u)u^\eta \|(1+\Lambda)^p w\|,
                     \qquad p>\delta_++\eta .                      \tag{3}
$$
确实 $\Lambda\le1$ 部分整片使用，$r<\Lambda\le2r$ 上代价再乘 $C r^{\delta_++\eta}$，$ru>1$ 时也有这一界。式 (3) 在**先乘任意位置函数之后**仍适用，只需控制右侧。这里的 $p$ 下文固定。

对 $0<q<1$ 令
$$
       \nu(q)=1-\mu(e^{iqx}),\qquad D_q=q^{-2}\nu(q)-Q/2 .
$$
由质心零，$|D_q|\le C T_q$，其中 $T_q=\mu(x^2\min(1,q|x|))\le Q$。由环带迭代 (1) 次行，对任意 $0<r<1/2$，
$$
             \langle v_j,T_q v_j\rangle\le C_r q^{2r}.
$$
按横位置的二幂壳求和即可，$1\le d\le1/q$ 的壳上用 $C qd^{1-2r}$，更大处用 $C d^{-2r}$。$v_j$ 的长度各阶矩有一致上盖，由实预解的余弦原像指数衰减。于是对任意 $\sigma<r'<r$，
$$
            \|(1+\Lambda)^p D_q v_j\|\le C q^{r'}.                   \tag{4}
$$
在 $\Lambda\le q^{-\theta}$ 上用 $|D_q|^2\le C Q T_q$，损失 $q^{-\theta(1+p)}$ 于范数，取 $\theta$ 充分小。外带用 $|D_q|\le C Q$ 及任意高长度矩。合并 (3)–(4)，误差保留整份 $h(u)u^\eta$。

## 主项也保留同一因子

写 $v(s)=J[(m^2+s^2)^{-1}]$，$\Re s>0$。在 $\Re s\ge q/2$ 有某个固定 $k$ 使
$$
  \begin{aligned}
     \|(1+\Lambda)^p v(s)\|&\le C q^{-k}(1+|s|)^k,\\
     \|P\nu(q) v(s)\|&\le C h(u)u^\eta q^{-k}(1+|s|)^k .            \tag{5}
  \end{aligned}
$$
首式用 $s^{-1}e^{-st}$ 在 $t\ge0$ 的余弦表示。取单位宽光滑分片，首片在零端恒一。每片质量变换二次分部，含零端的保留一阶边项，得到上盖 $C q^{-1}(1+|s|)^2 e^{-q(n-1)_+/2}(1+m^2)^{-1}$ 于中心 $n=0,1,\ldots$ 的片。各片长度支撑至 $n+C$，零端一片可先对偶延拓作时间光滑卷积，再由质量上盖取极限。乘长度权后可和。次式用 $\|\nu(q)\|\le2$ 及其与长度的强对易，再用 (3)。

在 $s$ 取 $\sqrt z$ 的固定小盘时有
$$
     \boxed{\quad
     \|P\nu(q)v(s)\|\le C h(u)u^\eta q^{-k} e^{-c l q}
               \quad(l\ge4,\ 0<q\le q_0(K)).
      \quad}                                                        \tag{6}
$$
具体先在 $P$ 中把正质量下端和自旋上端截到有限范围。由角零点 (1)，第 $n$ 个自旋行可除
$$
         \left(\frac{s-q+i\,\operatorname{sgn}(n)M}
                       {s+i\,\operatorname{sgn}(n)M}\right)^{|n|-2}
$$
而在 $\Re s>q/2$ 全纯。边线上的除数模为一，在远端半圆对固定截断的逆模趋一。向量还除去 $(1+s)^{k+1}$，由 (5) 和最大模得到保留 $h(u)u^\eta$ 的上盖。乘回时小盘上单因子模平方小于等于 $1-c q$，因 $M\le C_0$。撤截断即可。对 $s^2$ 求固定阶导数，由略小盘和 Cauchy 得到 $v_j$ 的 (6)。

最后取 $q=C_* \log(l)/l$，$C_*$ 充分大，$l$ 充分大。由 (6)，乘 $q^{-2}$ 后可取 $O(l^{-2})$ 的角衰减。(4) 的 $q^{r'}$ 上盖吸收对数，得到 $l^{-\sigma}$。有界 $l$ 用 (3) 于 $Qv_j$ 本身。证明 (1)。

**范围**　(5)–(6) 的除法允许 $\Re s>0$ 上的任意固定紧片。(4) 采用实预解的远横尾，故 (1)–(2) 对实正参数和任意固定幂成立。这里没有用实轴估计替代绕割线的复积分，也未以此宣布热核同幂。
