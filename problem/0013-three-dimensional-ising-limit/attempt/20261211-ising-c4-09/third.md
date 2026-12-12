# 任意实外场下的三阶累积量与协方差损失

本端 ising-c4-09。有限图上的推导，仅用 FKG、零场 GKS、[Ding–Song–Sun 推论 1.3](https://arxiv.org/pdf/2107.09243#page=2) 和条件化。实场可有任意符号。下文 $i,j,k$ 是带标签的三个站，允许重合。没有使用尺度律、临界性或几何输入。

## 定理

令 $\Gamma_{jk}(h)=\operatorname{Cov}_h(\sigma_j,\sigma_k)$，$G_{jk}=\Gamma_{jk}(0)$，$h$ 是有限铁磁 Ising 图上任意有限的实场。记 $\kappa_{ijk}(h)=\partial_{h_i}\Gamma_{jk}(h)$。则

$$
 \boxed{\displaystyle
      |\kappa_{ijk}(h)|^2
       \le 4\,\Gamma_{ij}(h)\Gamma_{ik}(h)
                         \big(G_{jk}-\Gamma_{jk}(h)\big).}          \tag{1}
$$

$i,j,k$ 的全部排列同时成立。单站三标重合时等号恒成立。特别地
$$
      |\kappa_{ijk}(h)|
               \le 2\sqrt{G_{ij}G_{ik}G_{jk}}.                     \tag{2}
$$

为便于核验，先把核心加强写成实变量的结论。固定 $i$ 其余各站场不动，令 $t=P_h(\sigma_i=+1)$，则 $\Gamma_{jk}(h)$ 为 $t$ 的凹二次多项式。推论 1.3 给 $0\le t\le1$ 上的上盖 $G_{jk}$。这里连**延拓到全实轴的这条抛物线**也有同一上盖。

## 预备

若某对站不连通，三阶联合累积量为零。$j=k$ 时 $\kappa_{ijj}=-2E_h[\sigma_j]\Gamma_{ij}$，(1) 为恒等式。$i=j$ 时 $\kappa_{iik}=-2E_h[\sigma_i]\Gamma_{ik}$，只需
$$
                     \Gamma_{ik}(h)\le (1-m_i^2)G_{ik},
                  \qquad m_i=E_h\sigma_i .
$$
固定其它场，$\Gamma_{ik}/(1-m_i^2)$ 是固定 $i$ 为正与为负时 $k$ 的两份条件均值之差的一半，不随 $h_i$ 变。调 $h_i$ 使 $m_i=0$，由 DSS 即得。$i=k$ 同理。

下文按站数归纳。单站已证。为明确归纳所需强度，先给出 (1) 在任一已有图上的积分结果。若 $a\le b$ 为逐坐标有序实场，则

$$
 \left|\sqrt{G_{jk}-\Gamma_{jk}(a)}
            -\sqrt{G_{jk}-\Gamma_{jk}(b)}\right|
 \le \sqrt{(m_j(b)-m_j(a))(m_k(b)-m_k(a))}.                        \tag{3}
$$

沿 $\gamma(s)=a+s(b-a)$，对 $\sqrt{\epsilon+G_{jk}-\Gamma_{jk}(\gamma(s))}$ 求导。由三角不等式和 (1)，导数绝对值至多
$$
     \sum_l (b_l-a_l)\sqrt{\Gamma_{lj}\Gamma_{lk}}
              \le\sqrt{\dot m_j\dot m_k}.
$$
再对 $s$ 积分并用一次 Cauchy–Schwarz，最后送 $\epsilon\downarrow0$。FKG 保证各被积项非负。这个推导也适用于折线及任意绝对连续的非减场路径。

## 删去一站

三站互异，删去 $i$，以 $D$ 表余图。给定 $i$ 为正或负时，余图上的场为 $h_{\hat i}\pm J_{i,\cdot}$，依次记为 $b,a$，满足 $a\le b$。写
$$
  r_+=\Gamma^D_{jk}(b),\quad r_-=\Gamma^D_{jk}(a),\qquad
  d_l=m_l^D(b)-m_l^D(a)\ge0,\qquad P=d_jd_k .
$$
令 $u=\sqrt{G_{jk}-r_+}$，$v=\sqrt{G_{jk}-r_-}$。由余图归纳所得 (3)，以及 $G_{jk}\ge G^D_{jk}$，有
$$
                              |u-v|\le\sqrt P.                     \tag{4}
$$
两根号内同时增加相同非负量，只会使差的绝对值减小。

另一方面，按两点条件协方差公式
$$
 \Gamma_{jk}(h)=t r_+ +(1-t)r_-+t(1-t)P,\qquad
 t=\Pr_h(\sigma_i=+).
$$
$h_i$ 变化时 $t$ 取遍 $(0,1)$。在全图用 DSS 得
$$
   G_{jk}-\Gamma_{jk}(h)=t u^2+(1-t)v^2-t(1-t)P\ge0
                                            \qquad(0\le t\le1).
$$
在 $0<t<1$ 除以 $t(1-t)$ 后取下确界，即
$$
                            \sqrt P\le u+v .                       \tag{5}
$$

(4)、(5) 给 $|u^2+v^2-P|\le2uv$。上式的二次多项式亦可写为
$$
          t^2u^2+(1-t)^2v^2+t(1-t)(u^2+v^2-P).
$$
它在全实轴都非负，从而
$$
       (\partial_t\Gamma_{jk})^2\le 4P(G_{jk}-\Gamma_{jk}).
$$
$P=0$ 时 (4) 直接给两端相同，导数为零。由于
$$
   \frac{dt}{dh_i}=2t(1-t),\qquad
       \Gamma_{il}(h)=2t(1-t)d_l\quad(l=j,k),
$$
最后一条导数界正是 (1)。这完成了归纳。

## 直接推论

对任意三枚非负窗 $f,g,k$，令 $\Gamma_h(f,g)$ 和 $\kappa_h(f,g,k)$ 为线性磁窗的相应读数。则
$$
 |\kappa_h(f,g,k)|^2
   \le 4\,\Gamma_h(f,g)\Gamma_h(f,k)
                     \big(\Gamma_0(g,k)-\Gamma_h(g,k)\big).         \tag{6}
$$
将 (1) 开根号并逐项求和，应用三组双变量非负数组的不等式
$$
     \sum_{i,j,l} A_{ij}B_{il}C_{jl}
                    \le \|A\|_2\|B\|_2\|C\|_2,
$$
其中 $A_{ij}=\sqrt{f_i g_j\Gamma_{ij}}$、$B_{il}=\sqrt{f_i k_l\Gamma_{il}}$、$C_{jl}=\sqrt{g_j k_l(G_{jl}-\Gamma_{jl})}$，范数是计数测度下的二次范数。该不等式对 $i$ 和 $(j,l)$ 各作一次 Cauchy–Schwarz。任意有号窗可在右端改用绝对值。若用三枚不同非负窗，还可取 (6) 的三个循环版本中的最小值。

任一固定有限支撑场及有限支撑窗可传到无限体积自由耗尽。对题定磁切线，$h$ 可由任意固定实光滑紧支窗作指数倾斜，$f,g,k$ 取非负光滑紧支窗。沿取到该切线的磁单位缩放场与窗即可。按 [矩收敛及 Wick 界](../20261211-critical-magnetic-path/paper/field.tex)，倾斜后的各固定阶矩收敛，故 (3)、(6) 同样成立，(3) 中两站可替换为两枚非负窗。更直接地，由 (6) 沿非负增量 $b-a$ 积分就得到该版本。

## 数值检查

[test/third.py](test/third.py) 在 2 至 10 站每种大小各生成 5000 组随机键与任意符号实场，跳过零场最小二点小于 $10^{-8}$ 的样本。按脚本的浮点阈值未检出反例。该项检查先于上面的证明，不承担证明任务。
