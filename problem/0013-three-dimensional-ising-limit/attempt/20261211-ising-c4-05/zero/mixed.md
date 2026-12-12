# 分离多盒的逐盒奇偶与独立标记

ising-05 · Lacia。条件证明。续[分离点严格性 (1)](strict.md)。用 09 [整壁各系数投影 (3)][distance]、01 [两盒合并][join]和所引上游输入。这里取固定多盒，保留每盒的占用奇偶，误差按各自首项计。前提中没有单盒首根余量或不同盒磁荷比的限制。

## 结论

先取无限原格。$k\ge2$ 个中心 $x_i$ 互距介于 $R$ 与 $LR$。每枚盒 $Q_{r_i}(x_i)$ 内有独立形式角表 $a_i$，非负包络 $v_i$ 各自在首根前，$r_i\ge1$。每盒写 $J_i=J(a_i)$，$q_i=J(v_i)$。取
$$
  \delta=\max_i(r_i/R+g_R q_i)\le c_{k,L}.
$$
将 $M(a)=E e^{\mathrm i\sigma(a)}$ 的压力 $-\log M$ 和磁荷 $J$ 依次记为 $F_0,F_1$。对 $p_i=1$ 或 $2$，从 $F_b(\sum_i a_i)$ 中只取每盒总次数**正且与 $p_i$ 同奇偶**的全部项，记所得级数为 $T_{b,p}$。令 $|p|+b$ 为偶，否则显然全零。按[严格性 (1)](strict.md)用同一中心表取
$$
  c_{0,p}=[z^p]P_*,\quad c_{1,p}=[z^p]J_*,\qquad
  L_{b,p}=c_{b,p}\prod_i J_i^{p_i},\qquad
  c_{b,p}\asymp_{k,L}g_R^{|p|-b}.
$$
允许在每盒独立选择恒等或沿同盒任意非负表 $w_i$ 的一次方向导数 $D_i$，令 $\mathcal D=\prod_i D_i$。对多重级数记 $\|A\|_v=\sum_\nu |[a^\nu]A|v^\nu$。则合窗仍在首根前，且有
$$
 \boxed{\qquad
    \|\mathcal D(T_{b,p}-L_{b,p})\|_v
          \le C_{k,L}\delta^\gamma(\mathcal D L_{b,p})(v).
 \qquad}                                                          \tag{1}
$$
导数在取奇偶以后施加，方向允许落在零剂量坐标。主项与原级数均逐系数非负。只占用部分盒的结果用该子表重做即可。$k=2$ 时，写 $G_{12}=G(x_1,x_2)$，四个主项为
$$
 \begin{array}{c|c|c}
 b & (p_1,p_2) & L_{b,p} \\ \hline
 0&(1,1)&G_{12}J_1 J_2\\
 0&(2,2)&G_{12}^2 J_1^2 J_2^2/2\\
 1&(2,1)&G_{12} J_1^2 J_2\\
 1&(1,2)&G_{12} J_1 J_2^2 .
 \end{array}                                                      \tag{2}
$$
特别是偶偶压差、单独一边取偶的磁荷均可在各自的量级上比较。

## 逐盒消息

于 $\partial Q_{\lfloor R/8\rfloor}(x_i)$ 取给壁条件消息
$$
    A_i=\frac{E[e^{\mathrm i\sigma(a_i)}\mid\text{第 }i\text{ 壁}]}{M(a_i)}
        =1+E_i+\mathrm i O_i,\qquad
    m_i=E[\sigma_{x_i}\mid\text{第 }i\text{ 壁}].
$$
$E_i$ 居中且为偶，$O_i$ 为奇。记 $\|\cdot\|_{v_i,\infty}$ 为在每个系数上先取图样上确界再作加权绝对和。在半宽 $\lceil4\delta R\rceil$ 的中间壁用 $g_{\lceil4\delta R\rceil}q_i\lesssim\delta^{1-\beta}$，由[整壁各系数投影 (3)][distance]得
$$
 \begin{aligned}
  \|D_i(O_i-m_i J_i)\|_{v_i,\infty}
       &\le C\delta^\gamma g_R (D_i J_i)(v_i),\\
  \|D_i E_i\|_{v_i,\infty}
       &\le C\delta^\gamma g_R^2 (D_i J_i^2)(v_i).
 \end{aligned}                                                     \tag{3}
$$
有 $\|m_i\|_\infty\le Cg_R$。每次出现 $O_i$ 计一份 $g_R J_i$，出现 $E_i$ 计两份，后者和 $O_i-m_i J_i$ 另得 $\delta^\gamma$。单盒 $J_i$ 的系数非负，故乘积中分配导数时可把全部非负比较式按 Leibniz 公式合并。

## 以总份数展开

写
$$
   Z=E\prod_i A_i,\qquad H=\ell\!\left(\operatorname{Im}\prod_i A_i\right),
   \qquad W=Z-1.
$$
零场给壁的条件独立性给出
$$
    F_0\Big(\sum_i a_i\Big)-\sum_i F_0(a_i)=-\log(1+W),\qquad
    F_1\Big(\sum_i a_i\Big)=H/(1+W).                                \tag{4}
$$
因为 $\ell$ 在含有全部壁的共同盒上有 $C_L/g_R$ 乘一次范数的上盖，$H$ 的每个乘积只需比 $Z$ 多付 $C_L/g_R$，见[有号投影][odd]。$W$ 每项至少两份，故 $\|W\|_v\le C_k\delta^2<1/2$。于是合窗沿整条射线配分严格正，且两项按 $W$ 展开绝对收敛。

展开 (4)，设某乘积在各盒分别用 $d_i$ 份，共 $N$ 份。其 $\mathcal D$ 后的加权绝对和至多
$$
       C_{k,L}^{N}g_R^{N-b}
              \left(\mathcal D\prod_i J_i^{d_i}\right)(v),          \tag{5}
$$
其中可计入同一 $N$ 上至多指数增长的项数。确实每个括号可选至多 $3^k$ 个乘积，括号数至多 $N$。若含任一 $E_i$ 或任一奇部余项，另乘 $\delta^\gamma$。要落在该签名，必须 $d_i=p_i+2l_i$，$l_i\ge0$。对每个 $D_i$ 有
$$
  g_R^{d_i}(D_i J_i^{d_i})(v_i)
    \le (d_i/p_i)(g_R q_i)^{2l_i}
                          g_R^{p_i}(D_i J_i^{p_i})(v_i).
$$
这是点值幂的微分恒等式或直接上盖，对 $q_i=0$ 也成立。于是 $N>|p|$ 的全部项求和只费 $O_{k,L}(\delta^2)$ 乘主项导数。取 $\gamma\le1$。

在 $N=|p|$ 中丢去 (3) 所列余项，余下恰为以 $1+\mathrm i m_i J_i$ 代替 $A_i$ 的形式展开。不同盒中心的条件磁化乘积在零场期望和磁泛函下与中心自旋乘积相同。因此 $N=|p|$ 且 $d_i=p_i$ 的和等于 $L_{b,p}$。由[严格性 (1)](strict.md)吸收 (5) 中的尺度系数，得 (1)。

## 削减任意一部分剂量

任取若干盒，每盒 $0\le u_i\le v_i$，将原系数的点值权 $v^\nu$ 换为
$$
  \prod_{\text{削减盒 }i}(v_i^{\nu_i}-u_i^{\nu_i})
               \prod_{\text{其余盒 }i}v_i^{\nu_i}.
                                                                    \tag{6}
$$
(1) 仍成立，右边也按同一权求和。每个削减盒用一阶方向导数 $D_{v_i-u_i}$ 在 $u_i+t_i(v_i-u_i)$ 上积分，参数独立，(3) 的内外壁及 $\delta$ 上盖固定。每项非负时 Tonelli 可以交换，带符号误差先按原系数取模即可，因同方向微分同一系数的贡献均同号。为避免不同原系数微分后落到同一指标而抵消，先对每个方向取单站，逐站使用 (1) 再以非负方向权求和。这也允许在其余各盒中同时保留一枚任意单站标记。

## 实际磁切线

取实际磁切线的任意正倍数，每盒角变量改为任意固定有限张非负有界紧支体窗的非负线性组合。$g_R$ 改成该单位的 $g(R)$，$c_{b,p}$ 用[切线分离系数](strict.md#传到切线)。先将每个固定试验退回原格，取格胞权乘磁单位 $U_N$。按[传递稿](limit.md)及[远端泛函][charge]，各单盒严格首根余量最终成立，固定系数、磁荷、方向导数均可传限，(4) 的配分比在射线上保有 $1/2$ 的下盖。正线性代换使左侧系数绝对和至多减小。压力不换单位，磁荷除以 $U_N$，由 $U_N g_{\rm lat}(NR)\to g(R)$ 得一致门槛。传每一固定有限部分和后取上确界即得 (1)，削减和方向可预先各列为独立颜色。常数不依赖色数或单窗配分的最小值。

[distance]: ../../20261211-ising-c4-09/rank/distance.md
[join]: ../../20261211-c4-01-dilation-order/rank/join.md
[odd]: ../../20261211-tangent-uniqueness/higher/signed.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
