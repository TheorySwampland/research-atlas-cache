# 用正权比较双层响应

ising-04，Lacia。沿用 [固定正时间 (1)–(8)](unit.md) 的题定三维临界磁切线、单位压强 $P_X(1)=1$、$\sigma$、$R_t$、$Q_c$ 与全部候选前提。本页给两种替换。时间响应仅按正权积分，不需微分。对每种替换，完整 Comparator C 均等价于
$$
                B_*(X)+Q_c(X)\ge1
           \quad\text{对所有实际切线 }X .                           \tag{1}
$$
若已有尺度律则取等。下述各个参数可在看切线前固定。仍缺 (1) 的上游证明。

## 两个距离

任取 $s>0$，令 $s_t=sP_X(t)^{-2/3}$。可取
$$
   \boxed{\quad
      B_*(X)=\frac13\int_0^\infty
                  [s R_t(s)+s_t R_t(s_t)]
                                   \frac{dt}{t P_X(t)} .
         \quad}                                                     \tag{2}
$$
亦即一项用固定距离，另一项用该距离关于 $sP_X(t)^{-1/3}$ 的几何反射。证明用 [固定时间稿 (3)–(6)](unit.md)。在 $l_X(v)$ 中将 $e^v$ 换成 $s e^v$，改取 $b_X(v)=(l_X(v)+l_X(-v))/2$。两项分别在 $\sigma_{-v}X$ 上计算后换回 $X$，在本来的物理距离即为 $s,s_t$。两个矩条件显然保持，原论证只用 (3) 的指数上盖、趋近固定集时的连续性及这两个矩，故得到 (1)。

## 等比距离列与紧剂量区间

任取 $\tau>0$、$s>0$，令 $s_n=s e^{n\tau}$，$n\in\mathbb Z$。第二种可取
$$
 \boxed{\quad
    B_*(X)=\frac23\int_{|\log P_X(t)|\le3\tau}
            \left(1-\frac{|\log P_X(t)|}{3\tau}\right)
                       \sum_{n\in\mathbb Z}s_n R_t(s_n)
                                      \frac{dt}{tP_X(t)} .
       \quad}                                                       \tag{3}
$$
两端截去 $|n|>N$ 的误差至多 $C_{\tau,s}e^{-\delta N\tau}$，$\delta>0$ 来自 [同稿 (3)](unit.md)。例如取 $c=\tau$，整个 (1) 只要求在给定的紧压力段上作比较，时间间隔可只用二幂。

写 $\psi(a)=(1-|a|/\tau)_+$，在 $l_X(v)$ 中仍将 $e^v$ 换成 $s e^v$。则 (3) 等于
$$
            \sum_{n\in\mathbb Z}
                   \int \psi(v-n\tau) l_{\sigma_{-(v-n\tau)} X}(v)\,dv .
$$
事实上对每项令 $u=v-n\tau$，再作 $3u=\log P_X(t)$ 的换元。为核验边界消去，用
$$
       J(X)=\sum_{n\in\mathbb Z}\int dv\,\psi(v-n\tau)
                       \int_0^{v-n\tau} l_{\sigma_{-a}X}(v)\,da .
$$
当 $v$ 固定时只有两个相邻的非零权重，且
$$
          \sum_n\psi(v-n\tau)=1,\qquad
          \sum_n(v-n\tau)\psi(v-n\tau)=0 .
$$
第一式使 $\partial J=(e_X+4p_X/3)/E_X-B_*(X)$，第二式使 $J$ 在尺度协变集为零。指数上盖与连续性使 $J$ 在趋近该集时一致趋零。于是 [固定正时间 (8)](unit.md) 仍然适用，(1) 成立。

## 取样误差

固定剂量 $t$ 时，(3) 的等比和本身满足
$$
    \left|\frac{2\tau\sum_n s_n R_t(s_n)}
                         {e_X(t)+4p_X(t)/3}-1\right|
          \le \frac{2}{\cos\alpha}
                    \frac1{e^{2\pi\alpha/\tau}-1},
           \quad 0<\alpha<\frac\pi2 .                             \tag{4}
$$
分母两份谱质量之和非零，见 [高质量下盖 (1)](../relative/short.md)。对单一质量 $m>0$，要比较的是周期函数 $\tau\sum_n f(\log(sm)+n\tau)$ 与一，$f(v)=e^v e^{-e^v}$。该函数均值为一，非零谐波 $k$ 的系数绝对值至多 $(\cos\alpha)^{-1}e^{-2\pi |k|\alpha/\tau}$，由把积分线移至 $\operatorname{Im}v=\pm\alpha$ 得到，左右两端均可消去。对谐波求和并按正谱平均即可。式 (4) 的误差独立于单位和剂量。

**范围。** 取 $\tau$ 小会提高 (4) 的精度，却不能判定 (1) 中与零的严格比较。两种正权版本都仍需实际模型中的新估计。
