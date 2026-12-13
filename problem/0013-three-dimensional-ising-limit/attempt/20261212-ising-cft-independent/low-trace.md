# 奇扇区的有限秩与偶扇区的局部迹类修正

取[恢复式 (1)–(4)](recapture.md)及其全部前提。$\|\cdot\|_{[1]},\|\cdot\|_{[2]}$ 分别按总动量积分迹范数、积分 Hilbert–Schmidt 范数平方后开根号。$\Pi$ 截至 $a+\delta$，$Q=1$ 或 $1-JJ^*$，对应奇、非真空偶。两种低能量结论不同。

## 奇扇区

对每个 $\delta<2m$，$\delta>0$，有
$$
  \boxed{\quad
        \int\operatorname{rank}\Pi_K\,d\bar K<\infty ,
     \qquad
       \|\Pi(L_n-U^n)\Pi\|_{[1]}\le C_{\rho,\delta} e^{-\rho nT}
                       \quad(\delta<\rho<2m).
                \quad}
 \tag{1}
$$
确实按[局部核](short-kernel.md)取此 $\rho$。因[支撑映射 (1)](plane-trace.md)的两个 $\Gamma$ 以及 $k_n$ 分别有多项式的算子范数和平方范数，$L_n$ 的 $[2]$ 范数有限。取一个充分大且固定的 $n$，由[恢复式 (1)](recapture.md)知 $\|\Pi U^n\|_{[2]}<\infty$。在 $\Pi$ 内 $U^n\ge e^{-nT\delta}$ 给第一项。带回 (1) 型误差，逐纤维迹范数至多秩的平方根乘 Hilbert–Schmidt 范数，再对 $K$ 用 Cauchy 即得第二项。

## 偶扇区

取局部核引理的某个 $\rho>0$。对任一 $0<\delta<\rho$，
$$
  \boxed{\quad
     \|\Pi Q\Pi\|_{[1]}<\infty,\qquad
     \|\Pi(L_n-U^n Q)\Pi\|_{[1]}
                       \le C_{\rho',\delta} e^{-\rho' nT}
                          \quad(\delta<\rho'<\rho).
                \quad}
 \tag{2}
$$
这里左右均须压缩。不要求实际双粒子空间有有限秩。

先取 $\Delta_n=L_{n+1}-U L_n$。这是[多步平滑 (2)](many-step.md)允许的两项之和，由[相邻差 (2)](recapture.md)有指数 $\rho$ 的平方范数上盖。该平滑稿的低谱版本给
$$
             \|\Pi\Delta_n\Pi\|_{[1]}
                     \le C_{\rho''} e^{-\rho'' nT}
                             \quad(0<\rho''<\rho).
 \tag{3}
$$
取 $\rho'<\rho''<\rho$。在[恢复式 (4)](recapture.md)的右端级数中再右压 $\Pi$，因此按 $[1]$ 也收敛，和的迹范数至多 $C e^{-\rho'nT}$。用原 $[2]$ 极限识别得到 (2) 后项。固定一次 $n$，$\Pi L_n\Pi$ 本身由三个因子的分解有有限 $[1]$ 范数。因 $\Pi U^{-n}$ 有界，即得 (2) 首项。该证明没有使用状态密度与散射相移之间的先验关系。

## 插入实际压力

记 $v=L-nT$，取 $n=\lfloor(1-\epsilon)L/T\rfloor$，$0<\epsilon<1$ 固定。$W=\lceil L^6\rceil$。在格上 $L$ 指 $\ell_R$ 步，$n$ 次 $T$ 后的余步准确用于 $v$。以 $\operatorname{tr}_{\rm ar}$ 表无限平面各纤维取迹后对 $d\bar K$ 积分。则
$$
 \boxed{\begin{aligned}
      W^{-2}\operatorname{Tr} [P_{L,W} Q_W]
          &=\operatorname{tr}_{\rm ar}
                    [e^{-LH}\Pi Q\Pi]+O(e^{-(a+\eta)L}),\\
      &\quad 0<\eta<\min\{\delta,\rho(1-\epsilon)\}.
 \end{aligned}}
 \tag{4}
$$
此处偶扇区选 $\rho'$ 充分接近 $\rho$，使 $\eta<\rho'(1-\epsilon)$。$\operatorname{Tr}$ 只在对应扇区。格距按上极限误差约定。为使 (4) 中的 $\delta$ 不多乘 $\epsilon$，需要以下额外一步。

按[有限柱 (1)](short-kernel.md)，先把 $P_{L,W} Q_W$ 换成 $e^{-anT}P_{v,W}\mathcal L_{n,W}$。格柱上 $\|P_{v,W}\|_1$ 在删真空后至多 $C(1+L)^b e^{-av}$，由[偶根 (2)](second.md)和奇谱相同的留段上盖，$W$ 是多项式即够。此误差满足 (4)。再用[一次闭合 (5)](plane-trace.md)，得
$$
          e^{-anT}\operatorname{tr}_{\rm ar}
                                [P_v L_n]
$$
及严格更小误差。$\Pi$ 两端压缩后的部分按 (1) 或 (2) 即得 (4) 主项。剩下的高能部分若只用 $L_n$ 多项式界，在 $v$ 上只得 $\delta\epsilon$。作下述估计。

对 $0\le j\le n$ 用相邻差向前展开。固定一个充分大的 $n_0$，
$$
           L_n=U^{n-n_0}L_{n_0}
                     +\sum_{j=n_0}^{n-1}U^{n-1-j}\Delta_j .
 \tag{5}
$$
首项留出固定正时间给局部迹，余下时间都可在高能区付 $a+\delta$。对每个 $\Delta_j$，取 $v_j\le C\log(2+j)$ 为[多步平滑 (2)](many-step.md)给出的总时间。记 $P_{\rm hi}=1-\Pi$。则对任一固定 $\delta<\rho_2<\rho$，
$$
       \|U(v_j)P_{\rm hi}\Delta_j P_{\rm hi}\|_{[1]}
                           \le C_{\rho_2} e^{-\rho_2 jT}.
 \tag{6}
$$
将 $v_j$ 时间从 $v$ 留出。将 (5) 代入，提取 $e^{-aL}$ 后，高谱在余下时间的代价与 (6) 一起至多
$$
            C\sum_{j=n_0}^{n-1}
                 e^{-\delta(v+(n-1-j)T-v_j)} e^{-\rho_2 jT}.
$$
$v_j$ 只损失关于 $j$ 的多项式。$\rho_2>\delta$，故总和为 $O(e^{-\delta L})$。取迹时在 $P_v L_n$ 右侧插入高低谱分解，左侧可配同一投影，因为 (5) 各项在左侧保留一段对数时间以后都已可迹。这里不需把 $U^n Q$ 整体当成迹类。

特别在奇扇区取 $\delta,\rho$ 任意接近 $2m$，$\epsilon$ 充分小，可让 (4) 中 $a+\eta$ 任意接近 $3m$。仅在余段 $v$ 用一次高能上盖会失去这个结论。
