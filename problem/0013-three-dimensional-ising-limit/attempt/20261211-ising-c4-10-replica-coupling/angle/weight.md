# 以两份局部振幅的平方计响应

这里沿用同一条[分层时钟 (1)](calibrate.md)。只更换证明里的标记权，所有观测量仍在真实原格上。前提与该稿相同。本页给可调的末端检验半径，下一页[末端格胞](native.md)处理半径小于粗格距时的情形并积分。

## 记号与传递

设
$$
 P(t)=A^{-1}E\sum_i v\min_e[c_e(t)^2 a_t^e(i)],\qquad
   Y(t)=\int_0^t P(s)\,ds,\qquad \gamma=1-2b/3>0 .
$$
由[分层精度 (3)](calibrate.md)及各层正鞅，$P(t)\le C P(s)$ 对 $t\ge s$ 成立。还有
$$
       \frac{c}{1+t}\le P(t)\le C,\qquad
               G(t)\ge \min_e B_e(t)^2 P(t).                       \tag{1}
$$
上盖直接用均值。为证下盖，补全后第 $e$ 层的物理精度为 $t_e=\epsilon\int_0^t c_e(u)^2du$，在 $t\ge1$ 时可比于 $\epsilon t/B_e(t)^2$。它不超过本层的 $C N^3/u_N^2$，$N=R$ 或 $S$。这是 $Nh_t\ge1$ 与滑动幂的直接结果。用[下尾 (3)、(6)](../clock/tail.md)传回配平协议，得 $a_t^e(i)$ 以概率至少 $3/4$ 大于 $c/(1+t_e)$，对每层每个位置成立。补全条件高斯核仍有非负协方差，因为每对隐藏方向都是非负向量，所以该稿 (3) 保持。$B_e(t)^2\lesssim(1+t)^{2b/3}$，故得下盖。固定小时间同理。

取 $T_0\le T\le R^3-1$，$0<S_0\le T$，$0<\eta\le1$，记
$$
   h=h_T,\qquad l=\eta h,\qquad
   V=Y(T)/Y(S_0),\qquad L_T=\log(2+T).
$$
$S_0$ 表保留的早期截止，$S=kR$ 仍是细格边长。以下先要求 $l\ge1/R$。若
$$
        \eta^{3-2b}V\le1,\qquad
        \eta^{3-2b}
             \left(\frac{1+S_0}{1+T}\right)^\gamma L_T\le1,        \tag{2}
$$
则对预先选好的充分小 $\epsilon$ 有
$$
            \boxed{\qquad T P(T)\ge c\,\eta^{3-2a} Y(S_0) .\qquad} \tag{3}
$$
常数与所有倍率、时刻及 $\eta$ 无关。右端的 $c$ 可依赖已选的 $\epsilon$。若 (2) 的一改成预置常数，只需相应减小一次 $\epsilon$。下面详列 (3) 在换单位、漂移、结论三处的核对。

## 末端单位、模式与概率

令
$$
 \widehat B_e=L_{e,l},\qquad \xi_e=\Xi_e/\widehat B_e,\qquad
 r_t^e=a_t^e/\widehat B_e,\qquad
 d_e(t)=\widehat B_e c_e(t),\qquad
 \beta_t=C_0\eta^{-b}\left(\frac{1+T}{1+t}\right)^{b/3}.
$$
则
$$
 \frac{\widehat B_e}{B_e(T)}\ge c\eta^{-a},\quad
 \beta_t\le C\eta^{-b}\left(\frac{1+T}{1+t}\right)^{b/3},
 \quad l^3\int_0^u\beta_t^2dt
     \le C\eta^{3-2b}\left(\frac{1+u}{1+T}\right)^\gamma .          \tag{4}
$$
当前单位的最大竖键密度至多 $\epsilon\int\beta_t^2dt$，与 $l^3$ 相乘至多 $C\epsilon\eta^{3-2b}$。所以[分层精度稿](calibrate.md#在末端小盒单位内计算)的局部估计可全部在半径 $l$ 施用。写 $l_{ij}=1\vee(l/d_{ij})^b$，$b_j=l_{ij}+l_{zj}$，标签与目标距 $4l$ 至 $6l$。长短记号 $l$ 与 $l_{ij}$ 分别有长度单位和无量纲。$B_i$ 指以 $i$ 为心固定倍 $M l$ 的观测邻域。

取 $C_0$ 使 $\beta_t\ge\max_e d_e(t)$，所有涉及 $\beta$ 的漂移证明仅用此上盖及同一二幂段的可比性。用[分层精度稿的互补模式](calibrate.md#互补模式)，所有 $d,r,\beta$ 换成本页值，$U_t^0=d(t)u_t$，$L(i,s)=U_s^0(i)\cdot r_T(i)$。按
$$
                 L(i,s)\left(\frac{1+s}{1+T}\right)^{b/3}
$$
分二幂档由低到高给出。这等于在 $L/\beta$ 前乘一个与 $i,s$ 无关的常数，且实际档号与 $\eta$ 无关，因 $L(i,s)=u_s(i)\cdot c(s)a_T(i)$。唯一活跃时刻的互补正响应仍记为 $U(i,s)$，现在取
$$
         w_s(i)=\min_e c_e(s)u_s^e(i),\qquad
         dQ_s(i,\omega)=\frac{v w_s(i)U(i,s)}{A P(s)}\,dP_0(\omega).
                                                                    \tag{5}
$$
$P_0$ 是原未定权的两段记录律。由 $d_e(s)r_s^e=c_e(s)a_s^e$，有
$$
    E[w_s(i)U(i,s)\mid\mathcal Z_s]
                  =\min_e[c_e(s)^2 a_s^e(i)] .
$$
$Q_s$ 与末端核的选定单位无关。确实，将正源 $f^e$ 除以 $\widehat B_e$ 写回物理单位，后验和该线性方程、$U$ 均不随 $\eta$ 改变，排序也已固定。下面只用 $[0,S_0]$ 上按 $P(s)ds/Y(S_0)$ 抽时刻，再按 $Q_s$ 抽取位置与记录的概率 $\overline Q$。所附目标 $z$ 按位置条件均匀抽取。

在当前单位下，$f_{\rm start}^e=\widehat B_e$ 且
$$
      f_{\rm end}^e(i)\ge
          \epsilon\widehat B_e\int_0^T w_s(i)U(i,s)\,ds.
$$
因而令 $K^e$ 为当前 $\xi_e$ 单位下的末值普通后验协方差，用[重排 (7)](order.md)的同一取小步骤，
$$
     P(T)\ge\epsilon\int_0^{S_0}\!\!P(s)E_{Q_s}
              \sum_z v\min_e
              \left[\frac{\widehat B_e^2}{B_e(T)^2}K^e_{iz}\right]ds .
                                                                    \tag{6}
$$
这里 $\sum_z$ 跑遍全区。该式在更小于原胞的 $l$ 也有意义，只要先给定正的 $\widehat B_e$。

## 早段只付对数熵

以[分层精度 (5)](calibrate.md)同一表示定义 $\alpha_j,\alpha'_{j,n}$。以下用
$$
                 c_-(t)=\min_e c_e(t),\qquad c_+(t)=\max_e c_e(t).
$$
为逐个 $s$ 处理 $t\le s$，仍取 $[r,2r]$，$r=s2^{-n}$，$n\ge1$。$Q_s$ 的这段终点密度分子为
$$
  E[\min_e c_e(s)^2 a_s^e(i)\mid\mathcal Z_{2r}]
                   \le C c_+(s) \min_e c_e(2r) a_{2r}^e(i) .
$$
故[邻域参考 (4)](neighbor.md)中可以取 $D_*=C c_+(s),\, H_*=P(s)$。所用的 $H(r)=A^{-1}E\sum_i v\min_e c_e(r)a_r^e(i)$ 与分层精度稿相同，始终有 $H(r)\le C$，$c_+(s)\le C$。由 (1)，对数至多 $C_M L_T$。故
$$
 \epsilon E_{Q_s,\pi_i}\int_0^s\!\sum_{j\in B_i}v b_j\beta_t|\alpha_j|dt
 \le C_M\left[\epsilon\eta^{3-2b}
    +\sqrt{\epsilon\eta^{3-2b}
                 \left(\frac{1+s}{1+T}\right)^\gamma L_T}\right].  \tag{7}
$$
在 $r\ge1$ 的段上按 (4) 的幂求和，在 $r<1$ 的段上保留 $r\beta_r^2\lesssim r\eta^{-2b}(1+T)^{2b/3}$ 再求和。没有把时间零的无穷多个小段分别按同一常数累加。

## 后段按全部历史积分

给定 $s$，$t\ge s$ 时按[任意源 (3)](source.md)、(5) 的 $w_s\le c_-(s)$ 和行列和有
$$
 E_{Q_s,\pi_i}\sum_{j\in B_i}v b_j|\alpha_j|
     \le C_M l^3\left[
          \beta_t+\frac{c_-(s)\beta_s H(t)}{P(s)}\right].
$$
注意 $H(t)\le P(t)/c_-(t)$。对第二项所用的双重积分，
$$
 \begin{split}
 \int_0^T \frac{\beta_t P(t)}{c_-(t)}
        \int_0^{t\wedge S_0}\!c_-(s)\beta_s\,ds\,dt
 &\le C\int_0^T t\beta_t^2 P(t)\,dt\\
 &\le C\eta^{-2b}T Y(T),
 \end{split}
$$
因为 $c_-(s)\beta_s/(c_-(t)\beta_t)\le C((1+t)/(1+s))^{2b/3}$ 对 $s\le t$ 成立。互补段在 (5) 下的条件密度仍为 $U/L$，与 $w_s$ 无关，按 $L/\beta$ 的排序给 $E[|\alpha'_{j,n}|\mid i,Z]\le C_M l_{ij}\beta_t$ 于活跃时。故
$$
 \begin{split}
 &\epsilon E_{\overline Q}\!
    \left[\int_s^T\sum_{j\in B_i}v b_j\beta_t|\alpha_j|dt+
       \sum_n\int_0^T\sum_{j\in B_i}v b_j\beta_t I_{j,n}|\alpha'_{j,n}|dt\right]\\
 &\hspace{45mm}\le C_M\epsilon\eta^{3-2b}V .
 \end{split}                                                        \tag{8}
$$

## 真实报告与高斯基准

记 $y,N$ 为[分层精度稿末值](calibrate.md#末值核)中的实际实场和用两段创新正交重组的纯高斯场，均按当前 $d$。在所有 $\eta$ 下，上述推导及自由盒计算给
$$
 E_{\overline Q}\sum_{j\in B_i} b_j |y_j-N_j|
 \le C_M\left[\epsilon\eta^{3-2b}V+
     \sqrt{\epsilon\eta^{3-2b}
             \left(\frac{1+S_0}{1+T}\right)^\gamma L_T}\right].     \tag{9}
$$
这里即使 (2) 不成立也可以使用 (9)。具体地，中央点局部均值的布朗括号与内外差的累积变差均至多 $C_M\epsilon\eta^{3-2b}$。附加漂移对局部均值按 $v b_j$ 求和的总变差至多 (7)–(8) 右侧之和乘 $C_M l^3$，因为 $\sum_j v b_j l_{jr}^2\le C_M l^3$。故将全图均值代回 $y-N$ 后只另付 $C_M\epsilon\eta^{3-2b}$ 乘一加该两份上盖之和，已并入 (9)。

若 (2) 成立，(9) 至多 $C_M\sqrt\epsilon$。两层纯高斯基准的无量纲精度至多 $C\epsilon\eta^{3-2b}$，在当前单位、所选目标环带中，零场核有统一正下盖。用[单层比较](power.md#从一对位置到传递)先选大 $M$ 再选小 $\epsilon$，得到 $E_{\overline Q}\min_e K^e_{iz}\ge c$。环带体积至少 $c l^3$，代回 (6) 用 (4) 即证 (3)。

下一页[末端格胞](native.md)用 (9) 在 $\eta=1$ 时的版本补齐最小尺度。
