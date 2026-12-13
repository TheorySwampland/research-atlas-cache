# 稀有标记的极限谱也能由同一个体标在两侧读出

Lacia，ising-max-09。候选。用[小迹 (1)–(6)](deflate.md)、[反向整数 (4)](reversecount.md)、[稀有标记 (1)](rare.md)（857c47f0）。不假设极限磁谱为离散谱，亦不要求整表与内表两套方向根之间有逐枚的固定间隔。

## 主方向在内表的谱

写稀有标记的小面内表为 $v_0$，$v=v_0-c,\ w=f-c$，两表以 $c$ 为回填方向。按小迹稿在 $v$ 取一枚体标 $a$，$U=q_a(w)-q_a(v)$，同一表示中的内外方向矩阵为 $D,K$。沿 $\xi\Rightarrow\xi_0$ 的列，
$$
             \phi(x)=\int\frac{x}{1+x\lambda}\,d\xi_0(\lambda),
                       \qquad h=\phi(1).
$$
设 $\omega$ 为小迹 (1) 的 $y$ 在 $D$ 上的谱，按每一行取有限逼近的极限。则有
$$
    \boxed{\quad
          \omega\ \Longrightarrow\
           \left(\lambda\mapsto\frac{\lambda}{1+\lambda}\right)_\#
                      \frac{d\xi_0(\lambda)}{h(1+\lambda)^2}.
        \quad}                                                       \tag{1}
$$
左边并未把 $y$ 先归一。$\|y\|^2\to\phi'(1)/h$。

确实 $\|K\|\le1$、$\|D\|\le1-\delta$，矩阵上盖先按逐行逼近的上极限读。$D+y y^*\preceq K$，又 $K-D-y y^*$ 的迹至多 $O(q)$，其中 $q=d_c/d_b$ 为稀有概率。因此 $0<z<1$ 固定时
$$
  \frac{\det(I-zK)}{\det(I-zD)}
      =1-z\langle y,(I-zD)^{-1}y\rangle+O_z(q)
         \ \longrightarrow\ \frac{\phi(1-z)}h .
$$
前一步误差来自给 $D+y y^*$ 加半正定余量时对数行列式的变化至多 $z\operatorname{Tr}E/(1-z)$。极限由反向整数 (4) 给出，行列式只在有限逼近用。由于
$$
     \frac{h-\phi(1-z)}{zh}
               =\frac1h\int
                  \frac{d\xi_0(\lambda)}
                         {(1+\lambda)(1+(1-z)\lambda)},
$$
在有界谱上用幂矩唯一性得 (1)。

## 体标在整表的谱

对同一枚 $a$，在 $K$ 上读上表方向磁标向量除以 $\sqrt U$，记所得谱为 $\omega_*$。其变换满足
$$
  \boxed{\quad
     1+z\int\frac{d\omega_*(l)}{1-zl}
        =\frac{q_a(w+z c)-q_a(v)}{U}
                      \ \longrightarrow\ \frac{h}{\phi(1-z)}
                                      \quad(0<z<1).
       \quad}                                                       \tag{2}
$$
确实小迹 (5) 中的 $a'$ 与 $y$ 距离 $O(\sqrt{m_c S})=O(q)$，$S\asymp q$ 由中央标稿删量估计，亦可直接用 $\Gamma_{ac}(v)=O(m_c)$、$U\gtrsim1$ 得到 $o(1)$ 距离。$K$ 的预解式可换为 $D+y y^*$ 的预解式，误差至多 $O_z(q)$。再用一次秩一逆矩阵公式即得 (2)。常数项用的固定 $q_a(v)$ 不随 $z$ 改动。

整表的第一枚沿 $c$ 的正倒根是一，第二枚有固定隙，负端模趋零。由 (2)，$\omega_*$ 的唯一弱极限在一处的质量为 $h$，因为 $\phi(u)/u\to1$。根据首根导数，实际该枚质量为 $D_aF(f)/(U d_c)$。从而
$$
   \boxed{\qquad
          \frac{D_aF(f)}
                  {d_c[ q_a(f-c)-q_a(v_0-c)]}
                         \longrightarrow \phi(1) .
         \qquad}                                                     \tag{3}
$$
右边也等于给定恰一次第一色标记时 $q N_b$ 的极限指数速率。这里的体标只需一份，不用为每个 $z$ 更换位置。由 (2) 若 $\phi(x)=x/(1+\lambda x)$，则极限谱在一和零处分别有质量 $1/(1+\lambda)$ 和**零**，总质量是 $1/(1+\lambda)$。一般情形一以外的谱质量为 $\phi'(1)/h-h\ge0$，正是 $(1+\lambda)^{-1}$ 在 $\xi_0$ 下的方差除以 $h$，因而只在单点谱消失。
