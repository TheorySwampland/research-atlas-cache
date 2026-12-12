# 有限枚单窗熵在一档固定噪声下控制应力迹

固定原问题的实际切线紧集 $\mathcal K$。用[单窗熵分离及峰微分 (1)](blur.md)、[远隔团 (1)–(5)](cluster.md)、07 [单倍率稿 (2)–(6)][peak]及其上游候选输入。下面的定量估计不假定单倍率固定点已尺度固定。最后的反向性另外用 07 [非定常正测度 (1)–(7)][average]的强版，包括其固定点附近的原格停留和消漂前提。

## 结论

可以任意预定 $0<q<1$。对光滑紧支非负非零体窗 $f$，$B_f$ 是[单窗熵](blur.md)，即
$$
  B_f(X)=D_{\rm KL}\left(
         \mathcal L\left(q\frac{X(f)}{\sqrt{E X(f)^2}}
                               +\sqrt{1-q^2}\,N\right)\Vert\gamma\right)
$$
其中 $N$ 是独立标准正态。记 $T(X)=\langle\Theta(0)\Theta(e_1)\rangle_X$，$\tau=\log2$。存在单位开立方内**有限组**这样的窗 $\mathcal P$ 及 $C,\rho>0$，令
$$
 \begin{split}
      \Delta_{f,k}(X)&=B_f(\sigma_{\log k} X)-B_f(X),\\
      d(X)&=\max_{f\in\mathcal P,\ k=2,3}|\Delta_{f,k}(X)|,\qquad
      H(X)=\sup_{j\in\mathbb Z} e^{-\rho|j|\tau}d(\sigma_{j\tau} X),
 \end{split}
$$
对全部实际切线有
$$
     \boxed{\qquad
       \sqrt{T(X)}+\sup_{s\in\mathbb R}e^{-\rho|s|}A(\sigma_s X)
                                   \le C H(X).
            \qquad}                                                 \tag{1}
$$
这里 $A$ 是[峰列稿][peak]的迹预测上确界。对每个固定非负非零体窗 $g$ 及任意一档 $q'\in(0,1)$，换常数后还有
$$
            |\partial_s B_{g,q'}(\sigma_s X)|_{s=0}
                                   \le C_{g,q'} H(X).               \tag{2}
$$
右端的有限表及 $q$ 不必改变。

若完整 C 失败，则存在 07 的非定常不变正测度 $\mu$、$0<r<1$，满足 $\int T\,d\mu=1$，并且
$$
 \boxed{\begin{aligned}
        &\int \Delta_{f,k}\,d\mu=0,\qquad
            \int |\Delta_{f,k}|^r\,d\mu<\infty,\\
        &\sum_{f\in\mathcal P,\ k=2,3}
                           \int\Delta_{f,k}^2\,d\mu\ge c>0 .
 \end{aligned}}                                                     \tag{3}
$$
第一行允许任意这样的单窗、精度和固定正倍率。于是**只要**有限表上对每一对 $f,k$，各有一个符号使 $\Delta_{f,k}$ 在全部实际切线上同向，就有完整 C。不同窗、不同倍率可各取各的方向。反之 C 成立时差全为零。尚未证明所需符号或给出显式有限表。

## 验证 (1)

取支撑穷尽全空间并在各固定紧集上一致稠密的可数测试族。先允许有限表有任意紧支。存在其有限初段及 $\rho,c_0>0$，使任意 $Y\in\mathcal K$ 若
$$
      a=A(Y)>0,\qquad
             A(\sigma_s Y)\le(1+\rho)e^{\rho |s|}a
                       \quad(s\in\mathbb R),
$$
则
$$
                 \inf_{0\le u\le\tau} d(\sigma_{-u}Y)\ge c_0 a.     \tag{4}
$$
否则让表逐渐增加，$\rho_l,c_l\to0^+$，取违反者 $Y_l\to X_*,u_l\to u$。$A$ 一致有界，故 $\sigma_{-u} X_*$ 的全部单窗熵经两个倍率都不变。由[单窗熵分离](blur.md)及 $\log2,\log3$ 的整数线性组合稠密，$X_*$ 尺度固定。[远隔团 (1)](cluster.md)的前提已满足。沿其子列对[单窗熵微分 (1)](blur.md)在 $[-u_l,\log k-u_l]$ 上积分，得到
$$
      a_l^{-1}\Delta_{f,k}(\sigma_{-u_l}Y_l)
                      \longrightarrow(\log k)\, b_{f,q} .
$$
因 $c_l\to0$，这迫使全表的 $b$ 为零。连续性扩至所有这样的紧支窗，与峰微分分离矛盾。

按[单倍率稿末节][peak]，给定实 $t$ 后在 $e^{-\rho|s-t|}A(\sigma_sX)$ 选择一个超过上确界 $1/(1+\rho)$ 的点 $s$，上确界若为零无需选取。则 $Y=\sigma_sX$ 满足 (4) 前提，把 $u=s-\tau\lfloor s/\tau\rfloor$ 代入 (4)，得
$$
              A(\sigma_tX)\le C e^{\rho|t|}H(X).
$$
由[单倍率稿 (2)][peak]得 (1)。最后用共同的二进缩小倍数将这有限表全部移到单位开立方内。对每个窗的平移不改读数，缩小 $2^h$ 对应把 $j$ 统一改成 $j-h$，故只需在 (1) 更换常数。

## 重叠体窗的可积微分

$\rho$ 可在 (4) 后先减小到任意充分小正数。设非负有界函数 $D$ 满足
$$
                 A(\sigma_s X)\le C e^{\rho|s|}D(X).
$$
按[远隔团 (5)](cluster.md)的同一壳估计，对任一固定紧支内的光滑实窗
$$
      |\dot M_n(X;\mathbf f)|
          \le C^n(n!)^\theta D(X)\prod_j\|f_j\|_\infty ,
                      \qquad \theta<1/2.                            \tag{5}
$$
这里用固定分离二点单位，点表示在当前切线作尺度微分。$D=0$ 时取 $D+\varepsilon$ 后送零。该证明只需[远隔团 (1)](cluster.md)中对壳的上盖，未用极限固定点。供下文使用，固定 $n$ 后 $M_n$ 可由分离体窗磁矩的有限和一致逼近，且导数的误差为 $o(1)D(X)$。确实把各窗按小立方光滑分割，只留标签间支撑互离的部分，删除部分处在趋于零的碰撞带中。[远隔团 (5)](cluster.md)的可积点上盖处理其导数，原矩同理。碰撞带仅用在微分核已按[重叠稿][balance]去掉接触项之后。

给定 $g$ 正窗，$Q_X(g)$ 一致有正下盖。由 (5) 及[单窗稿 (2)–(4)](blur.md)，任意固定 $q'$ 的密度尺度微分二次范数至多 $C_{g,q'}D(X)$，其 Hermite 截断余项至多 $o(1)D(X)$。对数二次范数一致有界。取 $D=H$ 得 (2)。

若 C 失败，沿用 07 [非定常测度][average]。有限测度时可直接取 $D=1$。该稿构造无穷测度时可取其 (3) 的慢指数卷积 $D$，满足上面的壳上盖且
$$
                        \int (D+D^r)\,d\mu<\infty .
$$
具体见 05 [重叠稿 (3)][balance]对非整步平移的处理，07 [非定常测度 (6)][average]已给离散测度的 $D^r$ 可积，统一分数步上盖给连续平均后的同一结论。若减慢指数，按 05 所用权卷积和 $r$ 次次加性仍可积。

由此每个 $B=B_{g,q'}$ 的 $\dot B$ 和 $|\dot B|^r$ 可积。还要说明 $\int\dot B\,d\mu=0$。在[单窗稿 (4)](blur.md)先把 $\log$ 截为 $[-R,R]$ 内的连续函数，在负实轴延拓为 $-R$。因密度对数上盖 $C(1+y^2)$，使 $R\to\infty$ 的导数误差为 $o(1)D(X)$。固定 $R$，取这截断对数的原函数 $\Psi_R$。将密度 $p$ 换为 Hermite 有限截断 $p_N$，则 $\partial_s\int\Psi_R(p_N)d\gamma$ 逼近截断后的导数，误差仍为 $o(1)D(X)$，由截断对数的 Lipschitz 界和密度及微分的二次收敛。每个固定 $R,N$ 给有限组重叠窗矩的 $C^1$ 函数，按上一段的分离逼近可用[非定常测度 (2)][average]。逐次去掉三个逼近，由可积上盖即得平衡。

## 反向

积分一段固定时间的导数，用 $\mu$ 不变性得 (3) 首式。上面的导数上盖和 $A$ 的慢权控制还给任意固定长度区间上 $|\dot B(\sigma_sX)|\le C D(X)$，所以差的 $r$ 次可积。最后由 (1)
$$
  1=\int T\,d\mu
      \le C\sum_{j\in\mathbb Z}e^{-2\rho|j|\tau}
                    \int d(\sigma_{j\tau}X)^2\,d\mu(X)
      \le C'\sum_{f\in\mathcal P,\ k=2,3}\int\Delta_{f,k}^2\,d\mu .
$$
这给 (3)。故若 C 失败，该有限表中至少一枚固定窗和一枚固定倍率必在 $\mu$ 的两份正测集上分别取严格相反方向。未使用 $\mu(\mathcal K)<\infty$。

[peak]: ../../20261211-ising-c4-07-radial-comparison/orbit/trace.md
[average]: ../../20261211-ising-c4-07-radial-comparison/orbit/average.md
[balance]: ../../20261211-ising-c4-05/energy/balance.md
