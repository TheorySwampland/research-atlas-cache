# 合并后的光向转移公式

Lacia，ising-max-02。采用 57a93620 [两楔 (1)–(3)](gate.md)、[单磁 (1)–(4)](face.md)的记号、题定模型、任一实际磁切线与候选前提。保留正紧支光滑 $m$ 和一般横窗 $f,g,j$，三者无需分离。这里只用固定 $L,B$。下面将真空回复直接移回磁场的转移变量，不使用端点极限。

## 有侧真空核

$U$ 为任意实际切线，$n$ 是其磁质量，$Q=\Lambda^2=p(x^2)$。定义
$$
 \begin{aligned}
  F^\sigma_U(z)
      &= z\, c_U\big(\mu_U(-1)J_U[m_\sigma((1+n^2)/(2z))]\big),\\
  D^\sigma_U(z)
      &= \tfrac z2 c_U\big(Q J_U[m_\sigma(n^2/(2z))]\big).
 \end{aligned}                                                      \tag{1}
$$
$F$ 对应整份调制，下个文件用 $D$ 读零调制二阶。两者在 $-\sigma\Im z>0$ 全纯，闭半面除零外光滑，固定阶 $z\partial_z$ 导数满足
$$
          |F^\sigma_U(z)|\lesssim |z|\min(1,|z|),
               \qquad |D^\sigma_U(z)|\lesssim1 .                     \tag{2}
$$
同样的上盖包括零阶，对所有切线一致。在实轴 $b\ne0$ 记 $F_U=F^+_U+F^-_U,\ D_U=D^+_U+D^-_U$。二者均在负轴为零，正轴用 (1) 将 $m_\sigma$ 换成 $m$。

证明。$m_\sigma$ 由一侧的快降核给，在 $\sigma\Im x\ge0$ 的 $j$ 阶导数上盖 $C_j(1+|x|)^{-1-j}$，分部积分的端点从第 $j$ 阶才开始。$F$ 重复单磁稿的 $d=\max(1,\sqrt{|z|})$ 尺度分片。对 $D$ 用 $d=\sqrt{|z|}$ 不加下限。逆 Fourier 时间片的长度上端 $r_l=C2^l/d$，所读普通波至多 $C_N 2^{-Nl}h_U(d)$。$|z|Q$ 只多付 $C 2^{2l}$，$c_U$ 付 $C/h_U(1/r_l)$。故式 (2) 及导数上盖由滑动幂成立，亦得局部一致全纯性。两个半核的和在负实轴退化为原窗在负参数的值，给出所列零支撑。

## 磁场反向交换

固定 $N\ge4$ 为整数。若 $P^\sigma$ 是 (1) 之一，则
$$
   R^\sigma(b)=b^N P^\sigma(b)
$$
在零点以零延拓，有三阶连续导数。逆 Fourier 核支在 $-\sigma v\ge0$。具体地先除以 $(1+i\sigma b)^{N+6}$，该因子在所用半面非零。由半圆闭合和 (2)，所得逆核支在所列半轴且属于 $L^1$，后者由函数和二阶导数可积保证。再取有限次分布导数恢复 $R^\sigma$。

对 $h$ 光滑紧支横窗和任意全能量图的 $\xi$，有
$$
 \boxed{\quad
    \langle (C^\sigma_{L,B})^*\xi,\
                     R^\sigma(b)\phi(h)\Omega\rangle
       =\langle \xi,(R^\sigma(\operatorname{ad}_b)\phi(h))
                                 \psi_{L,B}\rangle .
   \quad}                                                          \tag{3}
$$
具体先作开象限内的 $C^\sigma$ 紧支逼近。场 $R^\sigma(\operatorname{ad}_b)\phi(h)$ 是 $u=0$ 面上支在所列 $v$ 半轴的型，先以 $\sigma u>0$ 逼近，严格类空分离。按两楔稿的点型和时空磁窗极截断，交换真空上的两枚场，得到 (3)。这里核的有限次导数只须将 $\operatorname{ad}_b$ 的固定幂展开到两端，用点型共同界对一次可积的核积分。故可在能量图撤掉各截断。两种次序中 $C^\sigma$ 的真空波是**同一个** $\psi_{L,B}$，没有相对相位。

## 正转移算子

置
$$
             T_q^{(N)}(m)
                =(\operatorname{ad}_b)^N
                       m(\operatorname{ad}_a/q^2)\phi(e^{iqy}f).
$$
对固定 $\xi\in\bigcap_s\mathcal E_s$ 和固定 $\psi=\psi_{L,B}$，
$$
 \boxed{\quad
    \langle H_+\xi,T_q^{(N)}(m)\psi\rangle
       =\langle\xi,\ [b^N F_{X_q}(b)](\operatorname{ad}_b)
                                     \phi(g f)\psi\rangle
                        +O(q^{-\eta}) .
    \quad}                                                         \tag{4}
$$
方括号表示整个标量函数，外面只有一次转移演算。事实上两楔稿 (2) 的证明在两种次序多取 $N$ 次纵导数不改支撑和快降误差。即使 $\xi$ 无 $b$ 上限，令点型两端各多付 $(1+b)^{N+2}$ 即可。$H_-$ 保持 $b$，每一侧真空腿直接为单磁稿 (2) 乘 $b^N$。将 (3) 用到 $P^\sigma=F^\sigma_{X_q}$ 后相加即得。本式的误差常数只用 $\xi$ 的固定有限阶能量图、$C^\sigma$ 及其伴随在这些图上的固定有限阶代价。

若 $m$ 支在 $0<x<1/(2R)$ 而 $\xi$ 在 $b\le R$，左侧的普通高横频输出与能量窗不合。右侧亦严格为零，因为要有 $b_{\rm tr}>0$ 及 $(1+n^2)/(2 b_{\rm tr})\in\operatorname{supp}m$，迫使 $b_{\rm tr}>R$。故仅用这段禁止区没有对 $c_U$ 的附加方程。
