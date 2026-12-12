# 两个响应的曲率与早段标记漂移

沿用[邻域参考](neighbor.md)的有限表、位置 $i$、目标 $z$、局部半径 $h$、核 $l_{ij}$、权 $b_j,W_j$、创新 $B$。本页把正鞅参考换成一份正超鞅。可用它自身损失的漂移支付改选参考层的费用。

## 响应函数

固定 $0<\theta\le1/2$，定义
$$
                   m(x,y)=\min(x,y)^{1-\theta}\max(x,y)^\theta .
$$
它等于 $x^{1-\theta}y^\theta$ 与 $x^\theta y^{1-\theta}$ 的较小者，故非负、递增、凹、一次齐次。对正向量以 $m(w)$ 表 $m(w_X,w_Y)$。任意两个正向量 $w,r$ 有
$$
          m(w)\min_e r_e\le m(w r)\le m(w)\max_e r_e                \tag{1}
$$
其中 $w r$ 逐项相乘。

令 $r_t(l)$ 为正响应鞅，每一层写成
$$
    dr_t^e(l)=r_t^e(l)\sqrt{\epsilon v}\sum_j A^e_{lj}(t)\,dB_j(t).
$$
对 $j,l\in B_i$，用[邻域稿 (1)](neighbor.md)对两倍几何常数的版本，故
$$
  |A^e_{lj}(t)|\le C_M l_{lj}
                   \left(\beta_t+\frac{g_t(j)}{r_t^e(l)}\right),
    \quad g_t(j)=\min_e d_e(t)r_t^e(j),\quad \beta_t\ge\max_e d_e(t).
                                                                    \tag{2}
$$
取与当前位置、当前时刻无关的正向量 $w$。时段 $[r,2r]$ 上设
$$
              H_l(t)=m(w r_t(l)).
$$
定义 $\bar A_{lj}=\lambda_l A^X_{lj}+(1-\lambda_l)A^Y_{lj}$，其中在 $w_X r_t^X(l)\le w_Y r_t^Y(l)$ 时取 $\lambda_l=1-\theta$，反之为 $\theta$。则
$$
 \begin{split}
 \frac{dH_l(t)}{H_l(t)}
 &=\sqrt{\epsilon v}\sum_j \bar A_{lj}\,dB_j
  -\frac{\epsilon v}{2}\theta(1-\theta)
               \sum_j |A^X_{lj}-A^Y_{lj}|^2dt -dL_l ,
 \qquad dL_l\ge0 .
 \end{split}                                                       \tag{3}
$$
两条光滑幂函数分别按 Itô 公式计算，负漂移正好相同形式。取小只再减去两条幂函数之差在零的局部时的一半，除当前正值后即 $dL_l$。可用光滑凸函数逼近差的正部得到同一不等式。平手处两份布朗系数的差对 $dt$ 几乎处处为零，按所写规则选即可。

## 邻域参考的可支付方向

写
$$
 \begin{aligned}
       a_l&=\mathbf1_{l=i}+h^{-3}v W_l\mathbf1_{l\in B_i},
       &\Pi_t&=\sum_l a_l H_l(t),&
       \pi_l(t)&=a_l H_l(t)/\Pi_t,\\
      A_j^0(t)&=\sum_l\pi_l(t)\bar A_{lj}(t),&
      A_j^*(t)&=\sum_l\pi_l(t) A_{lj}^{e(l,t)}(t),&
      e(l,t)&\in\arg\max_e r_t^e(l) .
 \end{aligned}
$$
$e(l,t)$ 依**当前固定物理单位下的** $r_t$ 选大，不按 $w$ 或 $d(t)$ 选。由 (2) 和 (1)，逐条路径有
$$
     H_l(t)|A_{lj}^{e(l,t)}|
       \le C_M\beta_t l_{lj}\,[H_l(t)+H_j(t)] .
$$
因为 $H_l/\max r_t(l)\le m(w)$ 且 $m(w)g_t(j)\le\beta_t H_j$。与[邻域稿 (3)](neighbor.md)相同，先按 $j$ 用行和再用卷积上盖，即得
$$
              \sum_{j\in B_i}v b_j |A_j^*(t)|\le C_M h^3\beta_t .
                                                                    \tag{4}
$$
具体地，$H_l$ 项先求 $\sum_j v b_j l_{lj}$，所付至多 $C_M h^3$。$H_j$ 项用 $b_j\sum_l a_l l_{lj}\le C_M W_j$，然后由 $\sum_{j\in B_i} v W_j H_j\le h^3\Pi_t$ 支付。这里 $m(w)$ 已完全消去，常数不依赖两个权的比。

## 超鞅的对数费用

给定 $s\ge2r$，令
$$
       \eta_t(i)=E[H_i(s)\mid\mathcal Z_t],\qquad
       P_* =E\sum_i v H_i(s).
$$
目标概率 $Q$ 在位置、目标与第一段至 $t$ 的资料上的密度为 $v\pi_i^{\rm tar}(z)\eta_t(i)/P_*$，$\pi_i^{\rm tar}$ 是邻域稿中目标的条件律，和上面的相对权 $\pi_l(t)$ 分开使用。由凹性，
$$
                             \eta_t(i)\le H_i(t)\le\Pi_t.
$$
以 $dB_j=d\widetilde B_j+\sqrt{\epsilon v}\,\alpha_jdt$ 表 $Q$ 下的分解。则
$$
 \boxed{\quad
 \begin{split}
 \frac{\epsilon}{2} E_Q\!\int_r^{2r}\sum_j v
 \left[|\alpha_j-A_j^0|^2+\theta(1-\theta)\sum_l\pi_l
                              |A_{lj}^X-A_{lj}^Y|^2\right]dt
 \ \le\
       \log\!\left(\frac{C_M E\sum_l v H_l(r)}{P_*}\right).
 \end{split}
 \quad}                                                            \tag{5}
$$
确实，$d\log(\eta_t/\Pi_t)$ 在 $Q$ 下的漂移为左侧括号乘 $\epsilon v/2$ 再求和，另有 $\sum_l\pi_l\,dL_l\ge0$。终点对数非正。起点倒比的对数期望上盖由 Jensen 给出，
$$
  E_Q\log(\Pi_r/\eta_r)
       \le\log E_Q(\Pi_r/\eta_r)
       =\log\frac{E\sum_i v E_{\pi_i^{\rm tar}}\Pi_r}{P_*}.
$$
用[邻域稿 (2)](neighbor.md)列和得 (5)。上述计算可先停止于两份正密度的门槛和布朗积分的括号门槛，再用停止处的对数仍非正及非负漂移的单调收敛。有限表上的密度连续严格正，故这些停止时刻可取到所需整段。

由 Jensen，
$$
                  |A_j^0-A_j^*|^2\le
                       \sum_l\pi_l |A^X_{lj}-A^Y_{lj}|^2 .
$$
故 (4)–(5) 与空间 Cauchy 给出
$$
 \boxed{\quad
 \epsilon E_Q\!\int_r^{2r}\sum_{j\in B_i}v b_j\beta_t|\alpha_j|dt
 \le C_M\left[
         \epsilon h^3 r\beta_r^2+
        \sqrt{\frac{\epsilon h^3 r\beta_r^2}{\theta}
             \log\!\left(\frac{C_M E\sum_l v H_l(r)}{P_*}\right)}
                         \right].
 \quad}                                                            \tag{6}
$$
假设 $\beta_t\le C\beta_r$ 于该段。代价 $\theta^{-1/2}$ 只出现在标记之前的这段。特别地，无须把 $\epsilon$ 选成与 $\theta$ 同阶。[平方单位的严格幂](square.md)把早段的相对时长选成 $\theta$ 的固定幂。

本页只用有限表和 (2) 的局部模型输入。对数公式中比较量 $\Pi_t$ 不要求是某份归一概率的密度鞅。
