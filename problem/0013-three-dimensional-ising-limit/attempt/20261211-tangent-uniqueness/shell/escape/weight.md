# 固定参照下任意晚时刻的速度上盖

本节采用共形端[相邻原格](../../../20261211-conformal-locality/choice/drift/normal/window.md)及[二次公式](../../../20261211-conformal-locality/choice/beta/step.md)。
[多法向稿 (4)](../../../20261211-conformal-locality/choice/drift/normal/cubic.md)用与公共核坐标匹配的切线和停留区间端点误差。
这里需要在运动过程中**固定同一条参照切线**，不预设公共核有内部图，也不预设法向二次式无零点。
因而只说明获得无区间边缘误差的版本所需的差异。

## 记号

假设每条实际磁场切线各有尺度律。
取一条 $X$，在它的相对邻域中 $m=\dim M_Z$ 恒定。
$M_Z$ 是翻号偶、$O(3)$ 标量、能量三的径向空间。
在本文令 $m>0$。
取 $m$ 个固定分离磁矩的有限实线性组合组成 $F$，使
$$
      B_Z:M_Z\longrightarrow\mathbb R^m,\qquad
      v\longmapsto (B_v^{\rm ren}(F_i))_{1\le i\le m}
$$
在 $X$ 处保内积且满射。
存在性及缩小邻域后的一致可逆性见[共形端内部图的首段](../../../20261211-conformal-locality/choice/drift/normal/cubic.md)。
记 $\mu(t)$ 为 $R=e^t$ 时双窗归一的实际原格场，$p(t)=F(\mu(t))$。
读数计算用格站版本，割线用格胞版本，固定分离读数只差格宽正幂。
沿用相邻原格稿的 $H(t)$，将其中 $\rho$ 取小于当前共同能带半宽及磁速度权。
有 $H(t)\to0$、$\log H$ 为 $\rho$-Lipschitz，且每个固定分离读数 $f$ 都有
$$
                   |(f(\mu(t)))'|\le C_f H(t).                    \tag{1}
$$

## 在平峰处只用上界

先设 $s_i\to\infty$，$\mu(s_i),Z_i\to X$，其中 $Z_i$ 是具有尺度律的实际切线。
取 $\epsilon_i=H(s_i)\ge s_i^{-3}$，且有
$$
         H(s_i+w)\le2\epsilon_i\qquad (|w|\le 4\epsilon_i^{-1/8}).
$$
沿子列，[相邻原格 (2)、(5)、(6)](../../../20261211-conformal-locality/choice/drift/normal/window.md)给 $u,v\in M_X$ 都非零，实际场与 $Z_i$ 的割线范数 $d_i$ 满足
$$
    \frac{p(s_i)-F(Z_i)}{d_i}\to B_X v,\qquad
                   \epsilon_i=o(d_i).
$$
在同一无穷远坐标 $A_{Z_i}$ 上，一步增量除 $\epsilon_i$ 趋于 $\log2\,\langle w,u\rangle$，除 $d_i^2$ 则由[二次公式 (1)](../../../20261211-conformal-locality/choice/beta/step.md)趋于 $2\pi\log2\, C_X(w,v,v)$。
取收敛至 $u/|u|$ 的移动单位态作 $w$，即得
$$
                  \epsilon_i=O\big(|p(s_i)-F(Z_i)|^2\big).        \tag{2}
$$
若最后的三点系数为零，只会使左边为右边的低阶量。
移动单位态的选取由局部常重数和[变动球面配对](../../../20261211-conformal-locality/choice/drift/normal/charge.md)保证。

## 撤去平峰条件

存在 $X$ 的邻域 $\mathcal U$、$t_0,C$，使对任意 $t\ge t_0$ 和 $\mu(t),Z\in\mathcal U$，$Z$ 为实际切线时，
$$
          \boxed{\displaystyle
              H(t)\le C\big(|p(t)-F(Z)|^2+t^{-3}\big).}             \tag{3}
$$
否则取 $t_i\to\infty$、$\mu(t_i),Z_i\to X$ 的反例，右边括号为 $o(H(t_i))$。
从 $t_i$ 出发，若半径 $4H^{-1/8}$ 内存在高度超过两倍的位置，就向该位置移动，停在第一次达到两倍处。
$H$ 连续有上界，每列有限步后停止于 $s_i$。
总时差至多 $C H(t_i)^{-1/8}=o(t_i)$。
由 (1)，经过高度 $H_0$ 的一次移动，任意固定分离磁矩变化至多 $C_f H_0^{7/8}$。
按倍增序列求和总变化至多 $C_f H(s_i)^{7/8}$。
所以 $\mu(s_i)\to X$，且
$$
        |p(s_i)-F(Z_i)|=o(\sqrt{H(s_i)}).
$$
$\epsilon_i=H(s_i)$ 满足平峰条件，违反 (2)。
这个反例论证给出同一邻域内对所有参照的统一界。

## 可用的一整段窗口

取 $t_i\to\infty$，$\mu(t_i),Z_i\to X$，置
$$
             E_i=|p(t_i)-F(Z_i)|^2+t_i^{-3}.
$$
则对任意固定 $b$，有
$$
       \sup_{|s|\le b E_i^{-1/8}} H(t_i+s)\le C E_i .               \tag{4}
$$
在 $\mathcal U$ 中且 $|p(t_i+s)-p(t_i)|\le\sqrt{E_i}$ 时由 (3) 立即成立。
在所列窗口上应用 (1)，每个固定分离读数的变化至多 $C_{f,b} E_i^{7/8}=o(\sqrt{E_i})$。
因此坐标不能先越界，场也不能先离开邻域，否则取首次出口子列，极限的全部分离磁矩与 $X$ 相同。
这给 (4)。
同理，若 $r_i\to0$、$r_i\ge t_i^{-3/2}$，起点满足 $|p(t_i)-F(Z_i)|=O(r_i)$，则在任一长度 $O(r_i^{-1})$、时间仍不小于 $t_i/2$ 的区间内，只要坐标一直保持 $O(r_i)$ 距离，场律就一致趋于 $X$。
